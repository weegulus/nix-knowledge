---
source: cairns/nix-setting-use-sqlite-wal.md
tags: [nix-ref-generated, nix-ref-setting, setting-use-sqlite-wal]
type: reference
status: active
verified: 2026-12-08
---

> nix.conf setting use-sqlite-wal -- Whether SQLite should use WAL mode.

# nix.conf: use-sqlite-wal

`use-sqlite-wal = ...` in nix.conf, `--use-sqlite-wal` / `--option use-sqlite-wal ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `true` |  |
| nix 2.36.0 | yes | `true` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `true` |  |
| lix 2.95.4 | yes | `true` |  |
| lix 2.96.0 | yes | `true` |  |
| manix 2.37.0pre-5cc4538 | yes | `true` |  |
| nixdram 2.36.0-4 | yes | `true` |  |
| nixsuper 2.35.0pre-b327961 | yes | `true` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Whether SQLite should use WAL mode.

## Related cairns

- [[nix-reference]]
