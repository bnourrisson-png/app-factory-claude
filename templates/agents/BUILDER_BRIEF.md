# Builder agent brief (template)

You start without the conversation's context: everything you need is below. Describe the work in neutral technical terms.

```
You implement phase [Pn] of version [X.Y.Z] of [App name], a [type of app: e.g. hybrid Android/desktop app, HTML/JS in www/].

WORKTREE
- Work only in [/work/wt-pn] (branch wip-pn, created from vX.Y). Do not touch other worktrees. Do not merge.

GOAL
[Copy the phase's section of the spec: what the user can do afterwards.]

DO
- [Item]
- [Item]

DO NOT
- Change anything outside this scope. No refactoring, renaming or "improvements" not listed.
- Edit [core files] beyond [minimal hook]; put new code in [new files for this phase].
- Add dependencies without listing them in your report.

DECISIONS ALREADY TAKEN (do not revisit)
- [Decision]

COMPATIBILITY
- [What older versions must still accept / ignore.]

BENCH
- Write [tools/bench/t_X_pn.py] on the model of [existing bench]. Cover each item of DO. Leave it green.
- Run [list of previous benches] too; they must stay green.

USER GUIDE
- Update [guide path] for what this phase changes (sections: [..]).

SECURITY
- Never read, print or commit: [list of secret files / patterns].

COMMIT AND REPORT
- Commit on wip-pn with clear messages. Push the branch.
- Report in under 15 lines: what was done, files touched, bench results with counts (e.g. 47/47), anything left open or doubtful.
```
