---
source: cairns/nix-cli-alias-ls-store.md
tags: [nix-ref-generated, nix-ref-cli]
type: reference
status: active
verified: 2026-12-08
---

> nix ls-store -- alias of nix store ls

# nix ls-store (alias)

`nix ls-store` runs `nix store ls`. Read from the alias tables in each implementation's source; `nix __dump-cli` does not list aliases.

| implementation | alias |
|---|---|
| nix 2.35.6+jobserver (live) | Deprecated -> `nix store ls` |
| nix 2.36.0 | Deprecated -> `nix store ls` |
| determinate 3.24.5-main.59ec5e4 | Deprecated -> `nix store ls` |
| lix 2.95.4 | alias -> `nix store ls` |
| lix 2.96.0 | alias -> `nix store ls` |
| manix 2.37.0pre-5cc4538 | Deprecated -> `nix store ls` |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | Deprecated -> `nix store ls` |

## Related cairns

- [[nix-reference]]
- [[nix-cli-store-ls]]
