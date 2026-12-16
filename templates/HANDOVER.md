# [App name] — handover file ([date], [version] [state: in progress / built / delivered])

Read **first** in every new conversation of this Project. It replaces re-reading past conversations. **This file is the source of truth**: if any other document disagrees, this one wins.

## 1. Fixed rules
- **Default deliverables**: [e.g. APK + user guide PDF]. Everything else on request.
- **One version = one folder** on the author's computer: `[path]\X.Y.Z\`. Only the last two versions at the root; older ones in `Older versions\`.
- **Never overwrite or delete** a file on the author's computer: always a new name.
- **Agents**: strongest model to coordinate and for complex phases (one agent per phase, one git worktree each, the coordinator merges); mid model for simple phases; cheapest to read. Independent reviewer for big features only.
- **Economy**: only the delta requested; no unrequested work, reviews or opinions.
- **One conversation at a time updates this file.** Re-read just before writing.
- Language: [language], tone: [e.g. short answers].

## 2. Current state
- **[X.Y.Z] [built/delivered] on [date]**: [one-line summary].
  - Changes: [list by phase].
  - `main` = `[commit]`, fingerprint **[XXXX XXXX XXXX XXXX]** ([n] files).
  - Benches: `[t_x_p1]` [n/n], `[t_x_p2]` [n/n] (all green on the merge).
  - Release **[v…]** (APK `[first8…last8]`); desktop Releases `[windows-v…]`, `[mac-v…]`.
  - User guide [n] pages; screenshots [refreshed / not refreshed].
  - Stored on the computer in `[X.Y.Z]\` with `CHECKSUMS.txt`.
- **[Previous version]**: [one line].

## 3. Where the code is (source of truth = GitHub)
| Repository | Branch, tag | Role |
|---|---|---|
| `[owner/app]` (private) | `main` = `[commit]` | App, benches, CI |
| `[owner/app-desktop]` | `main` = `[commit]` | Desktop build (copies the web folder from the main repo) |

- **CI**: each push on `main` → build → sign → Release `v<version>-<run>` + `SHA256SUMS`. A commit with no effect on the app: cancel the run.
- **Version number**: `[where it lives: app constant, package.json…]`. Next: `[X.Y.Z]`.

## 4. Starting a working session
1. Clone `[repo]` into `[path]`.
2. Fetch tools from the Project: `[fingerprint.py, guide_pdf.py…]`.
3. New version: branch `vX.Y`, worktrees per phase, benches, reviewer for big features, user guide, fingerprint, merge `main` → CI → deliverables → computer folder → this file.

## 5. Security (mandatory)
- **Never** print, commit or send: [signing key and password: location], [licence private key: location], [API keys: location], [private data files: location].
- [Other rules.]

## 6. Open
- **Next version ([X.Y.Z])**: [items, each with the date it was requested].
- **Decisions**: [decision] ([date]).
- **To check on real hardware**: [items].
- **Waiting on**: [person / answer].
- **Ideas parked**: [items].
- **Ideas refused**: [item] (refused [date], [reason]).

## 7. Context and links
- [People and organisations involved, their role.]
- [Links to documents.]
