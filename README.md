<p align="center">
  <img src="assets/banner.svg" alt="app-factory-claude: build and ship real apps with Claude and its agents" width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-2EC4B6?style=flat-square"></a>
  <img alt="Android · Windows · macOS · Web" src="https://img.shields.io/badge/targets-Android%20·%20Windows%20·%20macOS%20·%20Web-FFB547?style=flat-square">
  <img alt="Python 3 tools" src="https://img.shields.io/badge/tools-Python%203-9B8CFF?style=flat-square">
</p>

<p align="center">
  <a href="#-five-minute-start"><b>Start</b></a> ·
  <a href="method/"><b>Method</b></a> ·
  <a href="templates/"><b>Templates</b></a> ·
  <a href="tools/"><b>Tools</b></a> ·
  <a href="ci/"><b>CI</b></a>
</p>

---

A working method, templates and tools for building and shipping **real** applications with Claude and its sub-agents, as a solo developer or a small team.

It comes from months of building a multi-platform app (Android, Windows, macOS, a small server and a website) almost entirely through Claude conversations. It contains the method only, not that app.

## 🧭 How a version flows

```mermaid
flowchart LR
    H[📄 Handover file] --> S[📝 Spec]
    S --> P1[🔧 Phase 1<br/>own agent + worktree]
    S --> P2[🔧 Phase 2<br/>own agent + worktree]
    S --> P3[🔧 Phase 3<br/>big feature]
    P3 --> R{{🔍 Independent<br/>reviewer}}
    P1 --> M[🔀 Merge<br/>all benches green]
    P2 --> M
    R --> M
    M --> C[⚙️ CI build<br/>sign + checksums]
    C --> D[📦 X.Y.Z folder<br/>on your computer]
    D --> H
```

## 📦 What you get

| | Folder | Contents |
|:-:|---|---|
| 🧭 | [`method/`](method/) | How to run a project with Claude: handover file, release phases, which model for which job, independent review, testing, saving credits, security, known pitfalls |
| 📝 | [`templates/`](templates/) | Ready to copy: handover file, Project instructions, conversation starter, release spec, briefs for builder, reviewer and reader agents |
| 🧰 | [`tools/`](tools/) | `fingerprint.py` (version fingerprint), `guide_pdf.py` (user guide to PDF), `bench/` (browser test bench with a fake device) |
| ⚙️ | [`ci/`](ci/) | GitHub Actions: signed Android APK (Capacitor) and Electron for Windows and macOS, each published as a Release with `SHA256SUMS` |

## 🚀 Five-minute start

1. **Create a Claude Project** for your app. Paste [`templates/PROJECT_INSTRUCTIONS.md`](templates/PROJECT_INSTRUCTIONS.md) into its instructions and fill in the brackets.
2. **Add the handover file**: copy [`templates/HANDOVER.md`](templates/HANDOVER.md) into the Project as `HANDOVER.md`. It is the single source of truth between conversations.
3. **Put your code on GitHub**, never in the Project. Claude clones it at the start of each working session.
4. **Open each conversation** with [`templates/START_MESSAGE.md`](templates/START_MESSAGE.md), followed by your request.
5. **For each version**, write a short spec from [`templates/RELEASE_SPEC.md`](templates/RELEASE_SPEC.md), then follow the [release workflow](method/03-release-workflow.md).
6. **When you need builds**, copy the workflow from [`ci/`](ci/) that fits your platform.

## 🔟 The method in ten lines

| # | Rule |
|:-:|---|
| 1 | **One handover file** says where the project stands. Claude reads it first, and nothing else unless the request needs it. |
| 2 | **Code lives in git**, not in chat and not in the Project's docs. |
| 3 | **Work on the delta**: only what was asked, no unrequested reviews or "improvements". |
| 4 | **A version is split into phases.** Each phase gets one agent and its own git worktree. A coordinator merges. |
| 5 | **The right model for the job**: strongest to coordinate and for hard phases, mid for simple edits, cheapest for reading. |
| 6 | **Big features get an independent reviewer** that never saw how the code was written. |
| 7 | **Every phase has an automated bench.** Nothing merges red. |
| 8 | **Every release is reproducible**: fingerprint, CI build, checksums, one folder per version. |
| 9 | **Secrets never enter** the conversation, the repo or the Project. |
| 10 | **Push often.** A conversation can stop at any time. What is pushed is never lost. |

## 📚 Method chapters

<table>
<tr>
<td width="50%" valign="top">

1. [Overview](method/01-overview.md)
2. [The handover file](method/02-handover-file.md)
3. [Release workflow](method/03-release-workflow.md)
4. [Models and agents](method/04-models-and-agents.md)
5. [Independent review](method/05-independent-review.md)

</td>
<td width="50%" valign="top">

6. [Testing](method/06-testing.md)
7. [Saving credits](method/07-saving-credits.md)
8. [Security](method/08-security.md)
9. [Known pitfalls](method/09-pitfalls.md)
10. [Deliverables](method/10-deliverables.md)

</td>
</tr>
</table>

## 📄 License

[MIT](LICENSE). Use it, adapt it, share what you learn.

> Independent project, not affiliated with or endorsed by Anthropic. "Claude" is a trademark of Anthropic, PBC; it is used here only to say which assistant the method is written for.

<p align="center"><img src="assets/logo.svg" alt="" width="48"></p>
