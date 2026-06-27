# Designing AI Systems: From Simple Prompts to Autonomous Agents

Three small, runnable examples — one per paradigm — that show not just *how* each
pattern works, but **which pitfall it exists to defend against**.

> A model is an engine. An AI system is the car.

Companion code for the talk / LinkedIn post *"Designing AI Systems."*

---

## The idea

Picking the model (GPT, Claude, Llama…) is the easy part. The real work is everything
around it — data, tools, memory, orchestration, guardrails, observability.

There are three ways to build with LLMs, and each one buys you more **capability** at
the cost of **control**:

| # | Paradigm | Who picks the steps? | Control | Rel. token cost | Best for |
|---|----------|----------------------|---------|-----------------|----------|
| 1 | **Single LLM Feature** | You (one prompt) | Highest | 1× | Summarize, classify, extract, translate |
| 2 | **Structured Workflow** | You (you draw the graph) | High | ~1–3× | Known multi-step processes; regulated work |
| 3 | **Autonomous Agent** | The LLM (plan → act → observe) | Lowest | ~10–100× | Open-ended, exploratory problems |

**Golden rule: start simple. Escalate only when you have to.**

---

## What's in here

Each folder is a self-contained example with its own README that doubles as a
build spec you can hand to **Claude Code**.

- [`01-single-llm/`](01-single-llm/) — **Support-ticket triage classifier.** One message in,
  validated JSON out. Defends against: format drift, hallucination, prompt injection.
- [`02-workflow/`](02-workflow/) — **Document processing pipeline.** parse → extract → validate →
  store → summarize. Defends against: silent step failures, partial writes, schema breakage.
- [`03-agent/`](03-agent/) — **Research-synthesis agent.** Plans, searches, reads, loops, writes a
  cited brief. Defends against: infinite loops, cost blow-up, unsafe actions, context overflow.

---

## The tradeoff, measured

Each example prints its own run metrics at the end (token cost, latency, step count).
Run all three on a roughly comparable task and fill this in — the numbers make the
capability-vs-control tradeoff concrete:

| Example | Tokens | Latency | LLM calls | Failure mode it prevents |
|---------|--------|---------|-----------|--------------------------|
| 01 single-llm | _fill from run_ | | 1 | format drift / injection |
| 02 workflow   | _fill from run_ | | N (fixed) | silent failure / bad writes |
| 03 agent      | _fill from run_ | | N (dynamic) | runaway loops / cost |

---

## Setup

```bash
git clone <your-repo-url>
cd designing-ai-systems
cp .env.example .env        # then add your ANTHROPIC_API_KEY
```

Each example is independent:

```bash
cd 01-single-llm
pip install -r requirements.txt
python main.py
```

Model names are read from `.env` (`MODEL=...`). Use a current model string — see the
[API docs](https://docs.claude.com/en/api/overview) for the latest list.

---

## License

MIT — see [LICENSE](LICENSE). Examples are intentionally minimal; they favor clarity
over completeness.
