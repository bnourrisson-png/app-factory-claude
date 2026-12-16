# 1. Overview

## The problem

Claude can write most of an application, but a real project outlives any single conversation. Without a method you get:

- each new conversation re-reading everything, or worse, guessing;
- decisions made in week 2 forgotten in week 6;
- one giant agent doing everything and drifting;
- "it works" claims nobody checked;
- builds nobody can reproduce;
- credits running out in the middle of a version, with half the work lost.

## The answer, in four parts

| Part | Chapter | One-line rule |
|---|---|---|
| Memory | [02](02-handover-file.md) | One handover file is the truth. Everything else is history. |
| Work | [03](03-release-workflow.md), [04](04-models-and-agents.md), [05](05-independent-review.md) | A version = phases; a phase = one agent in one worktree; a coordinator merges. |
| Proof | [06](06-testing.md), [10](10-deliverables.md) | Automated bench per phase; fingerprint and checksums per release. |
| Discipline | [07](07-saving-credits.md), [08](08-security.md), [09](09-pitfalls.md) | Only the delta. No secrets in chat. Push often. |

## Roles

- **You (the author)**: decide what to build, accept or refuse, merge pull requests, create anything that needs your identity (repositories, store accounts, signing keys), test on real hardware.
- **Coordinator** (the conversation itself, strongest model): reads the handover file, splits the work, launches agents, merges, runs benches, builds deliverables, updates the handover file.
- **Builder agents**: one per phase, each in its own git worktree.
- **Reviewer agent**: only for big features. Reads the request and the diff, never the builder's reasoning.
- **Reader agents** (cheapest model): read long files or logs and return a summary.

## Where things live

| Thing | Place |
|---|---|
| Code, benches, CI, user guide sources | Git repository (GitHub) |
| Handover file, specs, decisions, audits | Claude Project docs |
| Builds (APK, installers, PDF) | GitHub Releases + one folder per version on your computer |
| Secrets (signing keys, passwords, tokens) | Your computer and the CI secret store, nowhere else |
