# 03 · Autonomous Agent — Research-Synthesis Agent

**Shape:** `Plan → Act → Observe → (loop)`. The **LLM decides the steps.**

Give it a question. It plans, searches the web, reads results, decides whether it has
enough, loops if not, and finally writes a short **cited** brief.

This is the only example where you don't draw the graph — so it's the honest place to
show every guardrail an agent needs.

## Why this paradigm

- The path is genuinely unknown up front; the work is exploratory.
- The task is high-value enough to justify 10–100× the cost of a workflow.
- Reach for an agent **only** when a workflow truly can't express the task.

## Pitfalls this code MUST defend against

- [ ] **Infinite loops** — enforce a hard `max_steps` cap (env: `AGENT_MAX_STEPS`).
      Stop and return best-effort output when hit.
- [ ] **Cost blow-up** — track tokens across the whole run and abort if it exceeds
      `AGENT_TOKEN_BUDGET`. Print the running total.
- [ ] **Unsafe actions** — the agent may only call tools on an explicit **allow-list**
      (e.g. `web_search`, `read_url`). No file writes / shell / arbitrary calls.
      Anything not allow-listed is refused, not executed.
- [ ] **Context overflow** — prune / summarize history so the loop doesn't blow the
      context window after several steps.
- [ ] **Unpredictability** — log every plan, action, and observation (a full trace), so
      a run can be replayed and audited.

## Suggested files

```
03-agent/
├── README.md          (this spec)
├── main.py            (the Plan→Act→Observe loop + all the caps)
├── tools.py           (allow-listed tools only; everything else refused)
├── trace.py           (structured logging of each step for auditability)
└── requirements.txt
```

## Acceptance criteria

- [ ] `python main.py "your question"` returns a cited brief.
- [ ] The loop never exceeds `AGENT_MAX_STEPS`; hitting the cap is handled gracefully.
- [ ] The run aborts cleanly if `AGENT_TOKEN_BUDGET` is exceeded.
- [ ] A request to use a non-allow-listed tool is refused.
- [ ] A full step-by-step trace + final metrics (steps, tokens, latency) is printed.
- [ ] Compare the printed token count to example 02 — that gap IS the lesson.

## 🤖 Build this with Claude Code

> Read `README.md` and the root `CLAUDE.md`. Build a research-synthesis agent in this
> folder: a Plan→Act→Observe loop where the LLM chooses tool calls from an allow-list
> (web search + read URL only). Enforce AGENT_MAX_STEPS and AGENT_TOKEN_BUDGET from env,
> prune history to avoid context overflow, refuse non-allow-listed tools, and log a full
> trace of every step. End by writing a cited brief and printing step/token/latency metrics.
