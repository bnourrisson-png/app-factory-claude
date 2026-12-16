# 2. The handover file

The handover file (`HANDOVER.md` in the Claude Project) is the most important piece of the method. It replaces re-reading the history of past conversations.

Template: [`templates/HANDOVER.md`](../templates/HANDOVER.md).

## Rules

1. **It is read first, alone.** A new conversation reads the handover file and nothing else unless the request needs it. This is the single biggest credit saver.
2. **It is the source of truth.** If the roadmap, an old spec or a chat contradicts it, the handover file wins. Say so in the file itself, because old documents never update themselves.
3. **It is updated at the end of every working session**, by the conversation that did the work.
4. **One conversation writes it at a time.** A write replaces the whole file. Re-read it just before writing, then write. If two conversations run in parallel, only one of them touches it.
5. **Write it locally, then upload it.** Composing a long file inside a tool call is fragile. Write it to a local file, check it, then save it to the Project from that file.
6. **It holds state, not history.** Current version, commit hashes, where builds are, what is open, decisions with their date. Older versions shrink to one line each.

## Sections

| Section | What goes there |
|---|---|
| 1. Fixed rules | Your standing instructions: deliverables, folders, language, agents, economy |
| 2. Current state | Current version: what changed, commit, fingerprint, CI release, deliverables, benches and their counts; then one short block per older version |
| 3. Where the code is | Table of repositories, branches, tags; CI behaviour; how the version number is set |
| 4. Starting a session | Clone commands, tools to fetch, the release procedure in short |
| 5. Security | What must never leave your computer |
| 6. Open | Next version, things to test on real hardware, waiting on someone, ideas parked, ideas refused (with date) |
| 7. Context and links | People and organisations involved, links to documents |

## What makes a good entry

- **Dated decisions**: "Dark mode stays off by default (decided 3 Mar.)". Without the date, a later conversation may "fix" it.
- **Refused ideas are kept**, marked refused, so nobody proposes them again.
- **Exact identifiers**: commit hashes, release names, file paths, checksums (shortened).
- **"To check on real hardware"** lists: automated benches cannot see everything.
- **No secrets**, not even partially. Point to where they are ("signing key: on the author's PC"), never what they are.

## The conversation starter

At the end of a session, ask Claude for a short starter message for the next conversation: where things stand, what you have to do, what is planned next, plus the fixed reminders. Template: [`templates/START_MESSAGE.md`](../templates/START_MESSAGE.md).
