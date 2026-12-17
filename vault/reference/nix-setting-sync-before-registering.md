---
source: cairns/nix-setting-sync-before-registering.md
tags: [nix-ref-generated, nix-ref-setting, setting-sync-before-registering]
type: reference
status: active
verified: 2026-12-08
---

> nix.conf setting sync-before-registering -- Whether to call `sync()` before registering a path as valid.

# nix.conf: sync-before-registering

`sync-before-registering = ...` in nix.conf, `--sync-before-registering` / `--option sync-before-registering ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `false` |  |
| nix 2.36.0 | yes | `false` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `false` |  |
| lix 2.95.4 | yes | `false` |  |
| lix 2.96.0 | yes | `false` |  |
| manix 2.37.0pre-5cc4538 | yes | `false` |  |
| nixdram 2.36.0-4 | yes | `false` |  |
| nixsuper 2.35.0pre-b327961 | yes | `false` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Whether to call `sync()` before registering a path as valid.

## Related cairns

- [[nix-reference]]
