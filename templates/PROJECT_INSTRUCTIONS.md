# Claude Project instructions (template)

Paste the block below into your Claude Project's instructions and fill in the brackets.

```
Project [App name]: [one-line description of the app].

START (maximum economy)
- Read ONE file depending on the subject, nothing else:
  • app → HANDOVER.md (source of truth: current version, repositories, security, open items)
  • [other subject] → [its handover file]
- Do not read the roadmap, specs, audits or tools unless the request names them.
- Work only on the requested delta. No re-analysis, no unrequested opinion or proposal.
- If the request is ambiguous and expensive to redo: one short question before acting.

CODE
- The code is on GitHub ([owner/repo], [owner/repo-desktop]). The Project holds no code: always clone.
- Default deliverables of a version: [APK + user guide PDF], in [path]\X.Y.Z\. The rest on request.
- Agents: strongest model to coordinate and for complex phases (one agent per phase, git worktree), mid model for simple work, cheapest to read. Independent reviewer for big features only.

FILES ON MY COMPUTER
- Never overwrite or delete an existing file: always a new name.
- Design files ([CAD, 3D, …]): use as they are, do not modify or interpret them.

SECURITY
- Never print, show or commit: [signing key and password], [licence private key], [issued licences], [private data files].

END OF SESSION
- Update the handover file (one conversation at a time; re-read just before writing).

STYLE
- [Language], [short answers]. Official emails: formal register.
```
