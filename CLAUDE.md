# Project conventions (read me first)

This repo accompanies a talk on designing AI systems. It contains **three examples**,
one per paradigm, in `01-single-llm/`, `02-workflow/`, and `03-agent/`.

Each folder's `README.md` is the **spec** for that example. Build to the spec.

## Ground rules for every example

- **Language:** Python 3.10+. Keep dependencies minimal; list them in the folder's
  `requirements.txt`.
- **LLM SDK:** Anthropic Python SDK (`anthropic`). Read config from environment
  variables via `python-dotenv`. Never hardcode the API key or model name —
  use `os.environ["ANTHROPIC_API_KEY"]` and `os.environ.get("MODEL", ...)`.
- **Validation:** Use `pydantic` to validate any structured LLM output. Reject and
  retry on invalid output — never silently accept malformed data.
- **The point of each example is its guardrails.** Every README lists the pitfalls
  the code MUST defend against. Implement those defenses explicitly and comment them,
  because they are the teaching content.
- **Observability:** Print clear, structured logs of what happened, and at the end
  print run metrics: total tokens, wall-clock latency, and number of LLM calls.
- **No secrets in git.** `.env` is gitignored; only `.env.example` is committed.
- **Each example runs standalone** with `python main.py` from its own folder.

## What "done" looks like for a folder

- `python main.py` runs end-to-end on the sample input with no manual steps.
- The guardrails listed in that folder's README are all present and demonstrable
  (ideally with a `--demo-failure` style flag or a second sample input that trips them).
- The folder README's "Acceptance criteria" checklist is fully satisfied.
