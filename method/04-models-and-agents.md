# 4. Models and agents

## Which model for which job

| Job | Model tier | Why |
|---|---|---|
| Coordinating a version, merging, deciding | Strongest (e.g. Opus) | Needs the whole picture and judgment |
| Complex phase: protocol, crypto, sync, native code | Strongest | Mistakes are expensive to find later |
| Simple phase: texts, styles, renaming, a settings screen | Mid (e.g. Sonnet) | Good enough, much cheaper |
| Reading long files, logs, PDFs and summarising | Cheapest (e.g. Haiku) | Pure extraction |
| Independent review of a big feature | Mid, or strongest if it touches security | See [05](05-independent-review.md) |

## Agent rules

- **One agent per phase, one worktree per agent.** Never two agents in the same checkout.
- **Agents start cold.** They do not see the conversation. Everything they need goes in the brief: goal, files, constraints, decisions, bench, how to report. Templates in [`templates/agents/`](../templates/agents/).
- **Agents do not merge.** They commit on their branch and report. The coordinator merges.
- **Agents may not have every tool.** For example, sub-agents may not reach the Claude Project docs. Put the needed excerpts in the brief.
- **Write briefs soberly.** Domain vocabulary that sounds alarming out of context (security, medicine, finance…) can make an agent stop or refuse. Describe the technical task in neutral terms; the domain is rarely needed to write the code.
- **Ask for a short report**: what was done, files touched, bench result with counts, anything left open. Not a narrative.

## When not to use agents

- A small fix or a one-file change: the coordinator does it directly. Launching an agent costs a full cold start.
- Anything that needs your decision: ask first, then launch.
