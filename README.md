# AG2 Multi‑Agent Demo (Customer Support Triage)

## What this is
**Demo:** Multi-agent orchestration using AG2, routing customer questions via specialized roles. Designed for discussion, not a full product.

Roles:
- **TriageAgent**: classifies the query (technical vs. general) and routes it.
- **TechAgent**: handles technical issues (software/hardware).
- **GeneralAgent**: handles non-technical questions.
- **UserAgent**: simulates human input

## How to run
1) Python 3.10+
2) Install deps:
   ```
   pip install -r requirements.txt
   ```
3) Run:
   ```
   python main.py
   ```
If you need API keys, export them before running (e.g., `OPENAI_API_KEY`).

## Quick demo
- Input: "My laptop keeps shutting down randomly. Can you help?"
- Expected behavior: Triage routes to Tech; Tech returns a concise troubleshooting list. ~1–3 turns; hard cap at 10.

## What’s inside
- Entry point: `main.py`
- Orchestration: AG2 `AutoPattern` with `triage_agent`, `tech_agent`, `general_agent`, and a `user` agent.
- Logging: prints each speaker’s text and which agent handled the request last.

## Termination
- Stops when a final answer is produced or when `max_rounds` is reached (guardrail against loops).
- On stop, prints the last routed agent so you can follow the flow.

## Context & memory
- Current behavior: only the latest user message is considered to keep cost and complexity low.
- Next step: adopt AG2 Context Variables for session‑scoped state (e.g., `goal`, `plan`, `artifacts`, `decisions_log`, `turn_count`). Context variables are not auto-injected into prompts; they’re accessed explicitly via tools/system messages/handoffs, keeping prompts lean. See: [AG2 Context Variables](https://docs.ag2.ai/latest/docs/user-guide/advanced-concepts/orchestration/group-chat/context-variables/)

## Trade-offs (intentional)
- Kept scope tight and focused on a reliable demo path.
- Chose simplicity over breadth (one clear flow, minimal tooling).
- Prioritized clear logs and a safe stop over extra features.

## Known limitations
- Limited memory (last-utterance only for now).
- No UI; CLI only.
- Small eval set; mostly smoke-tested.

## What I’d add next
- Context Variables: persist `goal`, `plan`, `artifacts`, `decisions_log`, `turn_count` and selectively expose them to the LLM.
- A few golden tests and recorded outputs to catch regressions.
- A simple Critic role for output checks if correctness needs to be stricter.