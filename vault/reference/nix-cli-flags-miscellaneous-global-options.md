---
source: cairns/nix-cli-flags-miscellaneous-global-options.md
tags: [nix-ref-generated, nix-ref-cli]
type: reference
status: active
verified: 2026-12-08
---

> nix CLI flags, Miscellaneous global options: --help, --offline, --option, --refresh, --repair, --version

# nix CLI flag group: Miscellaneous global options

6 flags.

- `--help` : Show usage information.
- `--offline` / `--no-net` (alias)  (needs `nix-command`): Disable substituters and consider all previously downloaded files up-to-date.
- `--option` *name* *value*: Set the Nix configuration setting *name* to *value* (overriding `nix.conf`).
- `--refresh`  (needs `nix-command`): Consider all previously downloaded files out-of-date.
- `--repair` : During evaluation, rewrite missing or corrupted files in the Nix store. During building, rebuild missing or corrupted store paths.
- `--version` : Show version information.

## Related cairns

- [[nix-reference]]
