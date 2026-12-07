"""Local web UI: uv run brief-ui [--port 8765] [--no-browser]

One HTML page (ui_page.html) and a small JSON API on Python's built-in HTTP server, bound to 127.0.0.1.
It calls the same orchestrator.run() as the CLI, so the pipeline, verifier and output files are unchanged:
each briefing is still written to out/<client_id>_<trigger>/.

  GET  /            the page
  GET  /api/meta    clients, triggers, provider label (or the key error)
  POST /api/brief   {client, trigger, context, notes: [{title, date, body}]} -> briefing and verification report
"""

from __future__ import annotations

import argparse
import html
import json
import re
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .config import AS_OF, OUT_DIR, triggers
from .llm import LLM, LLMError
from .loader import load
from .orchestrator import ResolutionError, run
from .planner import UnknownTrigger
from .tools import resolve_client

PAGE = Path(__file__).with_name("ui_page.html")

# ---------------------------------------------------------------------------------------------------------
# Markdown -> HTML for the subset the briefing uses: headings, paragraphs, bullets, tables, blockquotes,
# rules, **bold**, *italic*, `code`, and two-space line breaks. [n] citations become links to the Sources row.

_CODE = re.compile(r"`([^`]+)`")
_FLAG = re.compile(r"⚠ \*(.+?)\*")
_BOLD = re.compile(r"\*\*(.+?)\*\*")
_ITAL = re.compile(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?![*\w])")
_CITE = re.compile(r"\[(\d+)\]")


def _inline(text: str, cite_links: bool = True) -> str:
    codes: list[str] = []

    def stash(m: re.Match) -> str:
        codes.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\x00{len(codes) - 1}\x00"

    t = _CODE.sub(stash, text)
    t = html.escape(t, quote=False)
    t = _FLAG.sub(r'<span class="flag">⚠ \1</span>', t)  # older inline style: ⚠ *reason*
    t = re.sub(r"⚠(?! )|⚠(?=\s*$)", "\x01", t)  # a bare ⚠ mark: filled in by md_to_html
    t = _BOLD.sub(r"<strong>\1</strong>", t)
    t = _ITAL.sub(r"<em>\1</em>", t)
    if cite_links:
        t = _CITE.sub(r'<a class="cite" href="#src-\1" data-n="\1">[\1]</a>', t)
    return re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], t)


def _cells(row: str) -> list[str]:
    return [c.strip() for c in row.strip().strip("|").split("|")]


def md_to_html(md: str, flag_reasons: list[str] | None = None) -> str:
    """Convert a briefing / verification report to HTML. Not a general Markdown parser.

    Each bare ⚠ becomes a small mark; with flag_reasons (one per ⚠, in order) the reason shows on hover."""
    out: list[str] = []
    lines = md.splitlines()
    section = ""
    i = 0
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if not s:
            i += 1
            continue
        if m := re.match(r"(#{1,3}) (.*)", s):
            level = len(m.group(1))
            section = m.group(2).strip() if level == 2 else section
            out.append(f"<h{level}>{_inline(m.group(2))}</h{level}>")
            i += 1
        elif s == "---":
            out.append("<hr>")
            i += 1
        elif s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(lines[i])
                i += 1
            head, body = _cells(rows[0]), [r for r in rows[1:] if not re.fullmatch(r"[|\s:-]+", r.strip())]
            t = ["<table>"]
            if any(head):
                t.append("<thead><tr>" + "".join(f"<th>{_inline(c)}</th>" for c in head) + "</tr></thead>")
            t.append("<tbody>")
            for r in body:
                cells = _cells(r)
                rid = f' id="src-{cells[0]}"' if section == "Sources" and cells[0].isdigit() else ""
                link = section != "Sources"
                t.append(f"<tr{rid}>" + "".join(f"<td>{_inline(c, link)}</td>" for c in cells) + "</tr>")
            t.append("</tbody></table>")
            out.append("".join(t))
        elif s.startswith(">"):
            quote = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote.append(lines[i].strip()[1:].strip())
                i += 1
            out.append("<blockquote>" + "<br>".join(_inline(q) for q in quote) + "</blockquote>")
        elif re.match(r"[-*] ", s):
            items = []
            while i < len(lines) and re.match(r"\s*[-*] ", lines[i]):
                items.append(lines[i].strip()[2:])
                i += 1
            out.append("<ul>" + "".join(f"<li>{_inline(x)}</li>" for x in items) + "</ul>")
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not re.match(r"\s*(#|\||>|[-*] |---$)", lines[i]):
                para.append(lines[i])
                i += 1
            if not para:  # a line the loop above refuses (e.g. "---x"): emit it as text
                para, i = [line], i + 1
            text = "\n".join(para)
            out.append("<p>" + "<br>".join(_inline(p.strip()) for p in re.split(r" {2,}\n", text)) + "</p>")
    reasons = iter(flag_reasons or [])

    def mark(_m: re.Match) -> str:
        reason = next(reasons, "")
        attr = f' data-reason="{html.escape(reason)}" tabindex="0"' if reason else ""
        return f'<span class="flagmark"{attr}>⚠</span>'

    return re.sub("\x01", mark, "\n".join(out))


# ---------------------------------------------------------------------------------------------------------
# API


def meta() -> dict:
    data = load()
    clients = [{"id": r.client_id, "name": r.client_name} for r in data["clients"].itertuples()]
    trig = [{"name": k, "question": v["question"]} for k, v in triggers().items()]
    try:
        provider, provider_error = LLM().label, None
    except LLMError as e:
        provider, provider_error = None, str(e)
    return {
        "clients": clients,
        "triggers": trig,
        "provider": provider,
        "provider_error": provider_error,
        "as_of": AS_OF.isoformat(),
    }


def brief(req: dict, out_root: Path = OUT_DIR, use_cache: bool = True) -> dict:
    client = str(req.get("client", "")).strip()
    trigger = str(req.get("trigger", "")).strip()
    context = str(req.get("context", "")).strip()
    notes = [n for n in req.get("notes") or [] if isinstance(n, dict) and str(n.get("body", "")).strip()]
    if not client or not trigger:
        return {"status": "error", "error": "Choose a client and a trigger."}
    res = resolve_client(client)
    if res.status != "resolved":
        return {
            "status": res.status,
            "error": f"Could not resolve {client!r}." + (" Did you mean:" if res.candidates else ""),
            "candidates": [{"id": c[0], "name": c[1], "score": round(c[2], 2)} for c in res.candidates],
        }
    try:
        r = run(
            res.client_id,
            trigger,
            context,
            llm=LLM(use_cache=use_cache),
            out_dir=out_root / f"{res.client_id}_{trigger}",
            log=lambda *_: None,
            extra_notes=notes,
        )
    except (LLMError, ResolutionError, UnknownTrigger, ValueError) as e:
        return {"status": "error", "error": str(e)}
    return {
        "status": "ok",
        "client_id": r.client_id,
        "client_name": r.client_name,
        "trigger": r.trigger,
        "summary": r.summary,
        "briefing_html": md_to_html(
            r.briefing_path.read_text(),
            json.loads(r.evidence_path.read_text())["verification"].get("flag_reasons_in_briefing_order"),
        ),
        "verification_html": md_to_html(r.verification_path.read_text()),
        "out_dir": str(r.out_dir),
    }


class Handler(BaseHTTPRequestHandler):
    out_root: Path = OUT_DIR

    def _send(self, code: int, body: bytes, ctype: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, obj: dict, code: int = 200) -> None:
        self._send(code, json.dumps(obj, default=str).encode(), "application/json; charset=utf-8")

    def do_GET(self) -> None:  # noqa: N802 - http.server API
        if self.path in ("/", "/index.html"):
            self._send(200, PAGE.read_bytes(), "text/html; charset=utf-8")
        elif self.path == "/api/meta":
            self._json(meta())
        else:
            self._json({"error": "not found"}, 404)

    def do_POST(self) -> None:  # noqa: N802 - http.server API
        if self.path != "/api/brief":
            self._json({"error": "not found"}, 404)
            return
        try:
            req = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        except json.JSONDecodeError:
            self._json({"status": "error", "error": "Request body is not JSON."}, 400)
            return
        try:
            self._json(brief(req, self.out_root))
        except Exception as e:  # noqa: BLE001 - show the failure on the page instead of dropping the request
            self._json({"status": "error", "error": f"{type(e).__name__}: {e}"}, 500)

    def log_message(self, fmt: str, *args) -> None:  # quieter than the default per-request log
        if not self.path.startswith("/api/meta"):
            super().log_message(fmt, *args)


def make_server(port: int = 8765, out_root: Path = OUT_DIR) -> ThreadingHTTPServer:
    handler = type("BoundHandler", (Handler,), {"out_root": out_root})
    return ThreadingHTTPServer(("127.0.0.1", port), handler)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="brief-ui", description="Local web page for generating briefings.")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-browser", action="store_true", help="don't open a browser tab")
    a = ap.parse_args(argv)
    srv = make_server(a.port)
    url = f"http://127.0.0.1:{srv.server_address[1]}/"
    print(f"✓ Client intelligence UI at {url}  (Ctrl+C to stop)")
    if not a.no_browser:
        threading.Timer(0.5, webbrowser.open, args=(url,)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
