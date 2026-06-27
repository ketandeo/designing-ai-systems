"""03 · Autonomous Agent — research-synthesis agent.

Entry point. See README.md for the full spec. The LLM picks the steps, so EVERY
guardrail matters: max_steps, token budget, tool allow-list, history pruning, full trace.

Usage: python main.py "What changed in EU AI regulation in 2025?"
"""

# TODO(Claude Code): implement per README.md
#   loop: plan -> act (allow-listed tool only) -> observe -> repeat until done/caps hit
#   enforce AGENT_MAX_STEPS and AGENT_TOKEN_BUDGET; prune history; log a full trace;
#   write a cited brief; print step/token/latency metrics.


def main() -> None:
    raise NotImplementedError("See README.md — build the agent loop here.")


if __name__ == "__main__":
    main()
