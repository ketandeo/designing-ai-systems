"""02 · Structured Workflow — document processing pipeline.

Entry point. See README.md for the full spec. The LLM is ONE node in a fixed graph;
everything else is deterministic code with logging, validation, and idempotent writes.
"""

# TODO(Claude Code): implement per README.md
#   parse -> extract (LLM) -> validate (pydantic) -> dedupe -> store (idempotent) -> summarize
#   log every step; route invalid docs to needs-review; print run metrics.


def main() -> None:
    raise NotImplementedError("See README.md — build the workflow pipeline here.")


if __name__ == "__main__":
    main()
