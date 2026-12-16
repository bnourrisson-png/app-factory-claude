# [App name] [X.Y.Z] — spec

**Date**: [date] · **Author's request**: [quote or summary] · **Status**: draft / accepted

## Goal
[One or two sentences: what the user can do after this version that they could not before.]

## In
- [Feature or fix 1]
- [Feature or fix 2]

## Out (explicitly not in this version)
- [Item] — [reason / later]

## Decisions already taken
- [Decision] ([date]). Do not revisit.

## Compatibility
- [Previous version receiving new data / files / packets: must ignore / must handle.]
- [Data migration, if any.]

## Phases
| Phase | Scope | Files owned | Model | Big feature (reviewer)? | Bench |
|---|---|---|---|---|---|
| P1 | [..] | [new files] | [strongest / mid] | [yes / no] | `t_X_p1` |
| P2 | [..] | [..] | [..] | [..] | `t_X_p2` |

Load order if phases add files to the same app: [p1, p2, …].

## Acceptance criteria
- [ ] [Observable behaviour 1]
- [ ] [Observable behaviour 2]
- [ ] All benches green after merge, including previous versions' benches.
- [ ] User guide updated (what's new, names, screenshots if the interface changed).

## To check on real hardware afterwards
- [Item]
