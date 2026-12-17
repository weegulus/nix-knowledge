---
source: cairns/nix-setting-impersonate-linux-26.md
tags: [nix-ref-generated, nix-ref-setting, setting-impersonate-linux-26, build-impersonate-linux-26]
type: reference
status: active
verified: 2026-12-08
---

> nix.conf setting impersonate-linux-26 -- Whether to impersonate a Linux 2.6 machine on newer kernels.

# nix.conf: impersonate-linux-26

`impersonate-linux-26 = ...` in nix.conf, `--impersonate-linux-26` / `--option impersonate-linux-26 ...` on the command line.

aliases: `build-impersonate-linux-26`

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `false` |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | yes | `false` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | yes | `false` |  |

## doc (nix 2.35.6+jobserver (live), determinate 3.24.5-main.59ec5e4, nixsuper 2.35.0pre-b327961)

Whether to impersonate a Linux 2.6 machine on newer kernels.

## Related cairns

- [[nix-reference]]
