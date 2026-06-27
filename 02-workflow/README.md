# 02 · Structured Workflow — Document Processing Pipeline

**Shape:** a fixed graph of steps you design. The LLM is just one node.

```
parse PDF/text → LLM extracts fields → schema-validate → dedupe → write to SQLite → summarize
```

You draw the graph; the model fills in one box. This is the workhorse of enterprise AI:
predictable, auditable, debuggable.

## Why this paradigm

- All the steps are known in advance.
- You need it to be repeatable and inspectable (great for regulated / audited work).
- The LLM does the fuzzy part (extraction); deterministic code does everything else.

## Pitfalls this code MUST defend against

- [ ] **Silent step failures** — an empty extraction or skipped step that passes through
      unnoticed. Defense: assert non-empty/expected results at each step; log every step's
      input and output.
- [ ] **Partial writes** — a crash mid-pipeline leaves half-written data. Defense: make the
      DB write **idempotent** (e.g. upsert keyed on a document hash) so re-running is safe.
- [ ] **Schema breakage** — the LLM returns fields in the wrong shape. Defense: validate the
      extraction with `pydantic` and hard-fail the document (route to a "needs review" bucket)
      rather than storing garbage.
- [ ] **Rigidity (acknowledge it)** — note in the README/log that a new document type means
      new code. That's the tradeoff, not a bug.

## Suggested files

```
02-workflow/
├── README.md          (this spec)
├── main.py            (orchestrates the fixed step graph over a batch of docs)
├── steps.py           (one function per step: parse, extract, validate, store, summarize)
├── schema.py          (pydantic model for the extracted document)
├── store.py           (SQLite, idempotent upsert keyed on doc hash)
├── samples/           (2–3 sample invoices/docs as text or tiny PDFs)
└── requirements.txt
```

## Acceptance criteria

- [ ] `python main.py` processes the sample batch and writes rows to SQLite.
- [ ] Re-running does NOT duplicate rows (idempotency proven).
- [ ] A deliberately malformed doc is routed to "needs review", not stored as valid.
- [ ] A per-step log is printed/saved (auditability), plus run metrics at the end.

## 🤖 Build this with Claude Code

> Read `README.md` and the root `CLAUDE.md`. Build a structured document-processing
> workflow in this folder per the spec: a fixed step graph (parse → extract → validate →
> dedupe → store → summarize) where the LLM only does extraction. Use SQLite with an
> idempotent upsert keyed on a document hash, validate extractions with pydantic, log
> every step, and route invalid docs to a needs-review path instead of storing them.
> Include 2–3 sample docs (one malformed) and print run metrics at the end.
