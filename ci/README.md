# CI

Two GitHub Actions workflows. Copy the one you need into `.github/workflows/` of your app's repository.

> **Untested templates.** These workflows have not been run as they are. Adapt paths, Node and Java versions, and the electron-builder config to your project, then watch the first run.

| File | Builds | Release name |
|---|---|---|
| [`android.yml`](android.yml) | Signed APK of a Capacitor app (`www/` + `android/`) | `v<version>-<run>` |
| [`desktop.yml`](desktop.yml) | Electron: Windows installer + portable, macOS dmg | `desktop-v<version>-<run>` |

Each Release carries `SHA256SUMS`. Keep the release name prefixes stable: anything that lists your Releases (a download page, a script) can rely on them.

## Android signing key (done once, by you, on your computer)

```bash
keytool -genkeypair -v -keystore release.jks -alias app \
        -keyalg RSA -keysize 4096 -validity 10000
base64 -w0 release.jks > release.jks.b64      # macOS: base64 -i release.jks -o release.jks.b64
```

- Paste the content of `release.jks.b64` into the secret `ANDROID_KEYSTORE_B64`, then delete `release.jks.b64`.
- Add `ANDROID_KEYSTORE_PASSWORD`, `ANDROID_KEY_ALIAS`, `ANDROID_KEY_PASSWORD`.
- **Back up `release.jks` and its passwords offline, twice.** Lose it and no installed copy can ever be updated.
- Never give the keystore, its base64 or its passwords to Claude, and never commit them. Claude writes the workflow; you enter the secrets.

The workflow prints the certificate's SHA-256 at each build. Write it once in your handover file and check it never changes.

## Getting the files onto your computer

- From the Release page, or with `gh release download TAG`.
- Check every file against `SHA256SUMS` before putting it in your `X.Y.Z/` folder ([deliverables](../method/10-deliverables.md)).
- A commit that does not change the app (docs only): cancel the run (`gh run cancel RUN_ID`) instead of publishing a useless Release.

## Sessions and permissions

A Claude session may be refused when creating Releases or pull requests directly (`gh pr create` → 403). Let CI create Releases, open pull requests with `gh api repos/OWNER/REPO/pulls -f title=… -f head=… -f base=main`, and merge them yourself.
