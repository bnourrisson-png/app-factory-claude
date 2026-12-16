# 5. Independent review

A builder agent grades its own work kindly. For big features, a second agent that never saw how the code was written reads the result.

Template: [`templates/agents/REVIEWER_BRIEF.md`](../templates/agents/REVIEWER_BRIEF.md).

## When

**Only for big features**: a new protocol or packet type, a new way devices connect, an onboarding flow, anything touching security or user data at scale.

Not for ordinary phases, small fixes, text changes or styling. The review costs a full agent run; spend it where a bug would be expensive.

## What the reviewer gets

- The author's request (or the spec section) for that phase.
- The diff of the phase (`git diff v1.4...wip-p3`), run in the phase's worktree.
- The project's security rules.

**Not** the builder's report or reasoning. The point is a fresh reading.

## What the reviewer checks

1. **Gaps**: something requested that is missing or only half done.
2. **Extras**: work that was not requested.
3. **Regressions**: behaviour that changed outside the phase's scope; compatibility with the previous version (old clients, old data, old file formats).
4. **Security**: no secret, key, personal or private data in code, tests, fixtures, screenshots or logs.
5. **Docs**: the user guide matches what the code does.

## What the reviewer returns

A short list, two levels:

- **Blocking**: must be fixed before merge.
- **To look at**: the coordinator decides.

**The reviewer fixes nothing.** The coordinator decides, and fixes or sends the phase back to its builder.
