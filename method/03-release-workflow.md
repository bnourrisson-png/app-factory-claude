# 3. Release workflow

A version goes from a short spec to deliverables on your computer in nine steps.

## 1. Spec

Write (or have Claude write) a short spec from [`templates/RELEASE_SPEC.md`](../templates/RELEASE_SPEC.md): goal, what is in, what is out, decisions already taken, acceptance criteria, phases. For a version driven by a review (usability, security), list each finding with your choice (do / don't / later).

If the request is ambiguous **and** expensive to redo, the coordinator asks one short question before starting. Otherwise it starts.

## 2. Branch and worktrees

```bash
git switch -c v1.4 main
git worktree add -b wip-p1 /work/wt-p1 v1.4
git worktree add -b wip-p2 /work/wt-p2 v1.4
```

One worktree per phase, so agents never edit the same checkout.

## 3. Phases

Split by area, not by size. A good phase:

- touches mostly its own files (new files per phase are easier to merge than edits all over the same file);
- has its own acceptance criteria;
- has its own bench.

Tip: if several phases must extend the same core file, give each phase its own new file (`feature-p1.js`, `feature-p2.js`…) loaded in a fixed order, and keep edits to the core file minimal. Note the load order in the handover file.

## 4. One agent per phase

Brief each builder with [`templates/agents/BUILDER_BRIEF.md`](../templates/agents/BUILDER_BRIEF.md): the phase's part of the spec, the worktree path, files it owns, the bench to write, "commit on your branch, do not merge". See [04](04-models-and-agents.md) for which model.

## 5. Bench per phase

Each builder writes or extends an automated bench and leaves it green. See [06](06-testing.md).

## 6. Independent review (big features only)

Before merging a phase that carries a big feature, a reviewer agent reads the request and the diff. See [05](05-independent-review.md).

## 7. Merge

The coordinator merges phases one by one into the version branch, resolves conflicts, then reruns **all** benches on the merged result. Then merges into `main`.

## 8. Build

- Bump the version number everywhere it lives (app constant, `package.json` of each repository).
- Update the user guide: what's new, changed vocabulary, new screens. Refresh screenshots when the interface changed.
- Run [`tools/fingerprint.py`](../tools/fingerprint.py) and commit.
- Push `main`: CI builds, signs and publishes a Release with checksums ([`ci/`](../ci/)).
- Build the user guide PDF with [`tools/guide_pdf.py`](../tools/guide_pdf.py).

## 9. Deliver and hand over

- Download the CI artifacts, check them against `SHA256SUMS`, put them in `<project folder>/X.Y.Z/` on your computer with a `CHECKSUMS.txt`. See [10](10-deliverables.md).
- Update the handover file.
- Write the conversation starter for next time.

## Push after every phase

Each phase branch is pushed as soon as it is green. If the conversation stops (credits, crash, timeout), the next one resumes from the branches, not from memory.
