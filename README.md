# app-factory-claude

A working method, templates and tools for building and shipping real applications with Claude and its sub-agents, as a solo developer or a small team.

It comes from months of building a multi-platform app (Android, Windows, macOS, a small server and a website) almost entirely through Claude conversations. It contains the method only, not that app.

## What you get

| Folder | Contents |
|---|---|
| [`method/`](method/) | How to run a project with Claude: the handover file, release phases, which model for which job, independent review, testing, saving credits, security, known pitfalls |
| [`templates/`](templates/) | Files to copy: handover file, Project instructions, conversation starter, release spec, briefs for builder, reviewer and reader agents |
| [`tools/`](tools/) | `fingerprint.py` (version fingerprint of the shipped files), `guide_pdf.py` (user guide HTML to PDF), `bench/` (browser test bench base) |
| [`ci/`](ci/) | GitHub Actions: signed Android APK (Capacitor) and Electron builds for Windows and macOS, each published as a Release with `SHA256SUMS` |

## Five-minute start

1. Create a Claude Project for your app. Paste [`templates/PROJECT_INSTRUCTIONS.md`](templates/PROJECT_INSTRUCTIONS.md) into its instructions and fill in the brackets.
2. Copy [`templates/HANDOVER.md`](templates/HANDOVER.md) into the Project as `HANDOVER.md`. It is the single source of truth between conversations.
3. Put your code on GitHub, never in the Project. Claude clones it at the start of each working session.
4. Open each new conversation with [`templates/START_MESSAGE.md`](templates/START_MESSAGE.md), followed by your request.
5. For each new version, write a short spec from [`templates/RELEASE_SPEC.md`](templates/RELEASE_SPEC.md), then follow [`method/03-release-workflow.md`](method/03-release-workflow.md).
6. When you need builds, copy the workflow from [`ci/`](ci/) that fits your platform.

## The method in ten lines

1. **One handover file** says where the project stands. Claude reads it first, and nothing else unless the request needs it.
2. **Code lives in git**, not in chat and not in the Project's docs.
3. **Work on the delta**: only what was asked, no unrequested reviews or "improvements".
4. **A version is split into phases.** Each phase gets one agent and its own git worktree. A coordinator merges.
5. **The right model for the job**: the strongest for coordination and hard phases, a mid model for simple edits, the cheapest for reading.
6. **Big features get an independent reviewer** that never saw how the code was written.
7. **Every phase has an automated bench.** Nothing merges red.
8. **Every release is reproducible**: fingerprint, CI build, checksums, one folder per version.
9. **Secrets never enter the conversation, the repo or the Project.**
10. **Push often.** A conversation can stop at any time (credits, crash). What is pushed is never lost.

## License

MIT, see [`LICENSE`](LICENSE).
