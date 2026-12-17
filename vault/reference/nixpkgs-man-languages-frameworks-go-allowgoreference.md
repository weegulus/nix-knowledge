---
source: cairns/nixpkgs-man-languages-frameworks-go-allowgoreference.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-go-allowgoreference

> nixpkgs manual, languages-frameworks/go.section.md: `allowGoReference` -- Whether the build result should be allowed to contain references to the Go tool chain.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/go.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#var-go-allowGoReference

### `allowGoReference` {#var-go-allowGoReference}

Whether the build result should be allowed to contain references to the Go tool chain. This might be needed for programs that are coupled with the compiler, but shouldn't be set without a good reason.

Defaults to `false`

## Related cairns

- [[nix-reference]]
