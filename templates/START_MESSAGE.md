# Conversation starter (template)

Paste as the first message of a new conversation in the Project. Ask Claude to write the next one at the end of each session.

```
[App name] — new conversation (after [X.Y.Z], [date])

We resume the [App name] project. Read HANDOVER.md first (it is the source of truth), nothing else unless my request needs it. [Language], short answers. Work only on what I ask.

Where we are
- [X.Y.Z] delivered on [date]: [2–4 bullet summary].
- Code: [owner/repo] main = [commit]; [owner/repo-desktop] main = [commit].
- Deliverables on the computer in [X.Y.Z]\: [files].
- Benches: all green ([n]). [Tested / not yet tested] on real hardware.

My to-do
- [Merge PR #n], [test X on a phone], [send Y to Z before date].

Planned for [next version]
- [Item, with the decision behind it.]

Reminders
- Default deliverables: [..] in X.Y.Z\. Only the last 2 versions at the root.
- Agents: strongest to coordinate and for complex phases (one per phase, worktree), mid for simple. Reviewer for big features only.
- Never overwrite or delete a file on the computer.
- Never print, show or commit: [secrets list].

My request: …
```
