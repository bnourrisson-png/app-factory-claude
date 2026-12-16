# Reviewer agent brief (template)

For big features only. Give the reviewer the request and the diff, **not** the builder's report or reasoning.

```
You review phase [Pn] of version [X.Y.Z] of [App name]. You did not write it. You fix nothing: you report.

WHERE
- Worktree [/work/wt-pn]. The change to review: `git diff vX.Y...wip-pn`.

WHAT WAS REQUESTED
[Copy the author's request or the spec section for this phase, word for word.]

CHECK
1. Gaps: anything requested that is missing or half done.
2. Extras: anything done that was not requested.
3. Regressions: behaviour changed outside the scope; compatibility with [previous version] ([formats / packets / stored data]).
4. Security: no secret, key, token, personal or private data in code, tests, fixtures, screenshots or logs. Rules: [security rules].
5. User guide: does it match what the code does?

You may read any file and run the benches ([commands]). Do not edit, commit or push.

REPORT (under 20 lines)
BLOCKING:
- [file:line] [problem] — [why it matters]
TO LOOK AT:
- [file:line] [point]
If nothing is blocking, say "No blocking issue".
```
