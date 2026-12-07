# DeepSeek run 4: the two run-3 failures, re-run after hardening the writer

A targeted re-run, not a full matrix: `uv run brief-eval --run deepseek-run4 --only R2,C005-meeting_prep
--no-cache`, same model and settings as [run 3](../deepseek-run3/).

Changes since run 3 (no prompt changed):
- `writer.py` validates a partly malformed reply section by section and bullet by bullet. Previously it went
  one top-level key at a time, so one bad bullet could drop every section (the likely cause of C005 in run 3).
  Anything dropped is listed in `verification.md` as "malformed writer output".
- `trace.json` keeps each LLM call's raw reply, so a failure can be diagnosed after the run.

| case | run 3 | run 4 |
|---|---|---|
| R2 (Corvane, upsell) | FAIL must_cite: 14 of 19 removed | **PASS**: 0 of 21 removed, 4 flagged |
| C005 (Marrowfield, meeting prep) | FAIL sections: no sections in draft | **PASS**: 3 of 20 removed, 3 flagged |

Read this with care:
- **Neither run used the new salvage path.** Both writer replies were valid as a whole (nothing was
  dropped). So the passes show that the run-3 failures were run-to-run variance, not that the salvage fixed
  them. The salvage is covered by unit tests (`test_salvage_*` in `tests/test_pipeline.py`).
- **R2's run-3 failure has no code fix.** The writer typed numbers instead of placeholders; the verifier
  removing them was the intended outcome. A writer retry when most bullets fail would address it, and is not
  built.
- Two cases, one run each: this says nothing about how often these failures happen. Measuring that needs
  repeated runs of the matrix.
