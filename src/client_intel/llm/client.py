"""Provider-agnostic LLM client.

The user sets one provider-named key (ANTHROPIC_API_KEY, OPENAI_API_KEY, GEMINI_API_KEY, OPENROUTER_API_KEY)
in .env; we pick the provider from whichever is set, use a cheap default model (config/providers.yaml), and
check the key at startup with a free "list models" call. Two SDKs cover everything: anthropic, and openai
(Gemini, OpenRouter and any LLM_BASE_URL endpoint speak the OpenAI-compatible API).
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import time
from dataclasses import dataclass

from dotenv import load_dotenv

from ..config import CACHE_DIR, REPO_ROOT, load_yaml


class LLMError(RuntimeError):
    """A provider/auth/network problem, with a message meant for the person running the tool."""


@dataclass
class LLMResponse:
    text: str
    input_tokens: int = 0
    output_tokens: int = 0
    model: str = ""
    cached: bool = False
    seconds: float = 0.0


@dataclass
class ProviderConfig:
    name: str
    sdk: str
    model: str
    key_env: str | None
    base_url: str | None
    price_in: float | None
    price_out: float | None

    def cost_usd(self, tin: int, tout: int) -> float | None:
        if self.price_in is None or self.price_out is None:
            return None
        return (tin * self.price_in + tout * self.price_out) / 1_000_000


def detect_provider() -> ProviderConfig:
    load_dotenv(REPO_ROOT / ".env", override=False)
    cfg = load_yaml("providers.yaml")
    provs = cfg["providers"]
    forced = os.getenv("LLM_PROVIDER", "").strip().lower()
    if forced:
        if forced not in provs:
            raise LLMError(f"LLM_PROVIDER={forced!r} is not one of: {', '.join(provs)}")
        name = forced
    else:
        name = next(
            (p for p in cfg["detection_order"] if os.getenv(provs[p]["key_env"] or "", "").strip()), None
        )
        if name is None and os.getenv("LLM_BASE_URL"):
            name = "openai"  # e.g. a local Ollama endpoint
        if name is None:
            envs = ", ".join(provs[p]["key_env"] for p in cfg["detection_order"])
            raise LLMError(
                f"No LLM API key found. Copy .env.example to .env and set one of: {envs}.\n"
                "  (Or run offline with LLM_PROVIDER=fake for a deterministic test run.)"
            )
    p = provs[name]
    model = os.getenv("LLM_MODEL", "").strip() or p["default_model"]
    price = p.get("prices", {}).get(model, [None, None])
    pin = float(os.environ["LLM_PRICE_IN"]) if os.getenv("LLM_PRICE_IN") else price[0]
    pout = float(os.environ["LLM_PRICE_OUT"]) if os.getenv("LLM_PRICE_OUT") else price[1]
    return ProviderConfig(
        name=name,
        sdk=p["sdk"],
        model=model,
        key_env=p["key_env"],
        base_url=os.getenv("LLM_BASE_URL", "").strip() or p.get("base_url"),
        price_in=pin,
        price_out=pout,
    )


def _friendly(cfg: ProviderConfig, e: Exception) -> LLMError:
    """Map SDK exceptions to a one-line, actionable message."""
    status = getattr(e, "status_code", None)
    msg = str(getattr(e, "message", e))
    who = f"{cfg.name} ({cfg.key_env or 'no key'})"
    low = msg.lower()
    if status == 401:
        return LLMError(
            f"✗ {cfg.key_env} was rejected by {cfg.name} (401 unauthorized). Check the key is complete and active."
        )
    if status == 403:
        return LLMError(f"✗ {who}: key lacks permission for this model/endpoint (403).")
    if status == 404:
        return LLMError(
            f"✗ {cfg.name}: model {cfg.model!r} not found (404). Set LLM_MODEL to a model your account can use."
        )
    if status in (402,) or "credit" in low or "quota" in low or "billing" in low or "insufficient" in low:
        return LLMError(
            f"✗ {cfg.name}: the account has no credit/quota left ({status}). Top up or use another key."
        )
    if status == 429:
        return LLMError(f"✗ {cfg.name}: rate limited after retries (429). Try again in a minute.")
    if status and status >= 500:
        return LLMError(f"✗ {cfg.name}: provider error ({status}). Try again later.")
    if "connect" in type(e).__name__.lower() or "timeout" in type(e).__name__.lower():
        base = f" at {cfg.base_url}" if cfg.base_url else ""
        return LLMError(
            f"✗ Could not reach {cfg.name}{base} ({type(e).__name__}). Check network / LLM_BASE_URL."
        )
    return LLMError(f"✗ {cfg.name}: {type(e).__name__}: {msg[:300]}")


class LLM:
    def __init__(self, cfg: ProviderConfig | None = None, use_cache: bool = True):
        self.cfg = cfg or detect_provider()
        self.use_cache = use_cache
        self._client = None
        if self.cfg.sdk == "anthropic":
            import anthropic

            self._client = anthropic.Anthropic(
                api_key=os.getenv(self.cfg.key_env), max_retries=2, timeout=120
            )
        elif self.cfg.sdk == "openai":
            import openai

            key = (
                os.getenv(self.cfg.key_env or "OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY") or "not-needed"
            )
            self._client = openai.OpenAI(api_key=key, base_url=self.cfg.base_url, max_retries=2, timeout=120)

    @property
    def label(self) -> str:
        base = f" via {self.cfg.base_url}" if self.cfg.base_url and self.cfg.name == "openai" else ""
        return f"{self.cfg.name} ({self.cfg.model}){base}"

    def preflight(self) -> None:
        """Free key check: list models. Raises LLMError with a readable message."""
        if self.cfg.sdk == "fake":
            return
        try:
            if self.cfg.sdk == "anthropic":
                self._client.models.list(limit=1)
            else:
                self._client.models.list()
        except Exception as e:  # noqa: BLE001
            raise _friendly(self.cfg, e) from e

    # ---- completion -------------------------------------------------------------------------------------
    def complete(self, task: str, system: str, user: str, max_tokens: int = 8000) -> LLMResponse:
        key = hashlib.sha256(
            json.dumps([self.cfg.name, self.cfg.model, task, system, user]).encode()
        ).hexdigest()
        path = CACHE_DIR / f"{key}.json"
        if self.use_cache and path.exists():
            d = json.loads(path.read_text())
            return LLMResponse(**{**d, "cached": True, "seconds": 0.0})
        t0 = time.time()
        if self.cfg.sdk == "fake":
            from .fake import fake_complete

            resp = fake_complete(task, user)
        else:
            try:
                resp = (
                    self._anthropic(system, user, max_tokens)
                    if self.cfg.sdk == "anthropic"
                    else self._openai(system, user, max_tokens)
                )
            except LLMError:
                raise
            except Exception as e:  # noqa: BLE001
                raise _friendly(self.cfg, e) from e
        resp.seconds = round(time.time() - t0, 2)
        resp.model = resp.model or self.cfg.model
        if self.use_cache and self.cfg.sdk != "fake":
            CACHE_DIR.mkdir(parents=True, exist_ok=True)
            path.write_text(
                json.dumps({k: v for k, v in resp.__dict__.items() if k not in ("cached", "seconds")})
            )
        return resp

    def _anthropic(self, system: str, user: str, max_tokens: int) -> LLMResponse:
        r = self._client.messages.create(
            model=self.cfg.model,
            max_tokens=max_tokens,
            system=system,
            messages=[{"role": "user", "content": user}],
        )
        if r.stop_reason == "refusal":
            raise LLMError(f"✗ {self.cfg.name} declined the request (refusal).")
        if r.stop_reason == "max_tokens":
            raise LLMError(f"✗ {self.cfg.name}: output hit max_tokens={max_tokens}; response truncated.")
        text = "".join(b.text for b in r.content if b.type == "text")
        return LLMResponse(
            text=text, input_tokens=r.usage.input_tokens, output_tokens=r.usage.output_tokens, model=r.model
        )

    def _openai(self, system: str, user: str, max_tokens: int) -> LLMResponse:
        r = self._client.chat.completions.create(
            model=self.cfg.model,
            messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
            max_completion_tokens=max_tokens,
        )
        choice = r.choices[0]
        if choice.finish_reason == "length":
            raise LLMError(f"✗ {self.cfg.name}: output hit max tokens; response truncated.")
        u = r.usage
        return LLMResponse(
            text=choice.message.content or "",
            input_tokens=getattr(u, "prompt_tokens", 0) or 0,
            output_tokens=getattr(u, "completion_tokens", 0) or 0,
            model=r.model or self.cfg.model,
        )


def parse_json(text: str):
    """Extract the first JSON object/array from a model response (tolerates ```json fences and prose)."""
    t = text.strip()
    fence = re.search(r"```(?:json)?\s*(.*?)```", t, re.S)
    if fence:
        t = fence.group(1).strip()
    start = min([i for i in (t.find("{"), t.find("[")) if i >= 0], default=-1)
    if start < 0:
        raise ValueError("no JSON found in model output")
    obj, _ = json.JSONDecoder().raw_decode(t[start:])
    return obj


def complete_json(llm: LLM, task: str, system: str, payload: dict, max_tokens: int = 8000):
    """Call the model with a JSON payload and parse a JSON reply.

    If the reply is not parseable JSON, retry once with the parse error (a *format* repair only; content is
    never re-asked). Returns (parsed_object, [LLMResponse...]).
    """
    user = json.dumps(payload, ensure_ascii=False, default=str)
    responses = [llm.complete(task, system, user, max_tokens=max_tokens)]
    try:
        return parse_json(responses[0].text), responses
    except ValueError as e:
        retry_user = (
            user
            + f"\n\nYour previous reply could not be parsed as JSON ({e}). Reply with the JSON object only."
        )
        responses.append(llm.complete(task + ":retry", system, retry_user, max_tokens=max_tokens))
        return parse_json(responses[-1].text), responses
