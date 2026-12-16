# 8. Security

Write your rules into the handover file's security section and the Project instructions. Claude then applies them in every conversation.

## Never in the conversation, a repository or the Project

- Signing keys (Android keystore, Apple certificates) and their passwords.
- Licence-issuing private keys and the licences you issued.
- API keys, deploy tokens, SSH keys, server credentials.
- Users' personal data and your own private data files.

Point to where they live ("keystore: on the author's PC, `keys/`"), never what they are. Ask Claude never to open, print or commit those files, and name them.

## CI secrets

Signing happens in CI from repository secrets (`ANDROID_KEYSTORE_B64`, `ANDROID_KEYSTORE_PASSWORD`…). You enter them yourself in GitHub settings. Claude writes the workflow; it never sees the values.

## Your computer

When Claude can reach folders on your computer:

- **Never overwrite or delete an existing file.** Always save under a new name. Make this a fixed rule.
- **Design files are taken as they are** (CAD, 3D models, signed documents): do not modify or "interpret" them.
- Keep private files in a clearly named folder (for example `Private (do not share)/`) and tell Claude to stay out of it.

## The signing key is forever

On Android, the signing certificate identifies your app. Change it and existing installs cannot update; store and developer-verification registrations are tied to it. Back it up offline, twice. Never regenerate it.

## Third-party services

Before adding a hosted service or plugin, check what leaves your machine and where it is stored. For a sensitive project, a "team memory" or analytics service in another country can be a bigger risk than the convenience it brings.

## Reviews

For anything exposed (a website, an admin page, a server), have a security review done as its own task, and write the accepted risks into the handover file with the date.
