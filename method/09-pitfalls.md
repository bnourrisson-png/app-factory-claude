# 9. Known pitfalls

Things that actually went wrong, and the fix.

| Pitfall | Fix |
|---|---|
| Credits ran out halfway through a version | Push every green phase; update the handover file before the session gets long |
| Two conversations updated the handover file; one erased the other | One writer at a time; re-read just before writing |
| The roadmap said one thing, the code another | The handover file is the only source of truth, and says so |
| A builder agent stopped on domain vocabulary | Brief agents in neutral technical terms |
| An agent "finished" but the bench was never run | The brief demands the bench result with counts; the coordinator reruns it |
| `gh pr create` or creating a Release from the session was refused (403) | Open PRs through `gh api repos/OWNER/REPO/pulls`; let CI create Releases; the author merges and creates anything that needs their identity |
| A download started in the background on the user's computer was killed when the command ended | Download in the foreground, in resumable chunks: `curl -C - --max-time 40 -o file URL`, repeated |
| A file over the transfer limit could not be sent to the computer | Generate a temporary GitHub asset link (`curl -s -o /dev/null -w '%{redirect_url}' -H 'Accept: application/octet-stream' …/releases/assets/ID`) and download it on the computer |
| The user guide showed screenshots of the previous version | Add "refresh screenshots" to the release checklist when the interface changes |
| The desktop app ran last version's web code | The desktop repo copies the web folder from the main repo; make the copy a release step |
| A free hosting plan delivered "secret" environment variables empty to functions | Check how your host treats secret variables on your plan before relying on them |
| An antivirus flagged a new domain while its certificate propagated | Wait for propagation before announcing; do not add exceptions |
| The desktop app could not open a serial device held by another app | Detect the timeout and show the user what to close, instead of hanging |
| Old files piled up at the root of the deliverables folder | Keep only the last two versions at the root; move older ones into `Older versions/` |
