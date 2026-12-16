# 10. Deliverables

## One folder per version

```
<Project folder>/
  1.4.0/
    app-1.4.0.apk
    app-1.4.0-setup.exe
    app-1.4.0.dmg
    app-1.4.0-user-guide.pdf
    CHECKSUMS.txt
  1.3.2/
  Older versions/
  Private (do not share)/
```

- **Default deliverables** are decided once (for example: APK + user guide PDF). Everything else on request.
- **Only the last two versions at the root.** Older ones go to `Older versions/`.
- **Never overwrite**: a rebuilt file gets a new name.

## Proof of what was shipped

- **Fingerprint**: [`tools/fingerprint.py`](../tools/fingerprint.py) hashes every shipped source file and writes a short fingerprint into the app (shown in its About screen). Two builds with the same fingerprint ship the same code.
- **CI checksums**: each Release carries `SHA256SUMS`. After download, check every file against it and write the result in `CHECKSUMS.txt`.
- **Handover file**: commit, fingerprint, Release name, first and last characters of each checksum.

## User guide

Keep the guide as HTML in the repository (`www/guide/` or `docs/guide/`), so the app can show it offline and CI or [`tools/guide_pdf.py`](../tools/guide_pdf.py) can print it to PDF. Each version updates: what's new, changed names, new screens, refreshed screenshots, the version on the cover.

## Distribution

Decide early how people get the app (store, your own download page, direct file), and announce versions through one channel. A direct-file channel (messaging apps) loses track of who has which version.
