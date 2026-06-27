"""01 · Single LLM Feature — Support-ticket triage classifier.

Entry point. See README.md for the full spec and the pitfalls this must defend
against. Build out schema.py, prompt.py, and samples.py, then wire them here.
"""

# TODO(Claude Code): implement per README.md
#   1. load env (ANTHROPIC_API_KEY, MODEL)
#   2. for each sample ticket: call the model, validate with pydantic, retry on failure
#   3. print validated JSON + run metrics (tokens, latency)


def main() -> None:
    raise NotImplementedError("See README.md — build the triage classifier here.")


if __name__ == "__main__":
    main()
