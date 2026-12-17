---
source: cairns/nix-man-command-ref-env-common-windows-known-folders.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-env-common-windows-known-folders

> nix 2.35.6+jobserver (live) manual, command-ref/env-common.md: Windows: Known Folders -- On Windows, [Known Folders][windows-known-folders] provide standard locations for application data on Windows.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/env-common.md`
url: https://nix.dev/manual/nix/latest/command-ref/env-common.html#known-folders

### Windows: Known Folders {#known-folders}

On Windows, [Known Folders][windows-known-folders] provide standard locations for application data on Windows.

[windows-known-folders]: https://learn.microsoft.com/en-us/windows/win32/shell/known-folders

The relevant folders are:

- [`%APPDATA%`]{#env-APPDATA} — per-user roaming application data
- [`%LOCALAPPDATA%`]{#env-LOCALAPPDATA} — per-user local application data
- [`%PROGRAMDATA%`]{#env-PROGRAMDATA} — system-wide application data

## Related cairns

- [[nix-reference]]
