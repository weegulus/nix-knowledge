---
source: cairns/lix-man-command-ref-nix-build-notes.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-command-ref-nix-build-notes

> lix 2.96.0 manual, command-ref/nix-build.md: Notes -- `nix-build` is essentially a wrapper around `nix-instantiate` (to translate a high-level Nix expression to a low-level [store derivation]) and `nix-store --r...

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/command-ref/nix-build.md`

## Notes

`nix-build` is essentially a wrapper around
[`nix-instantiate`](nix-instantiate.md) (to translate a high-level Nix
expression to a low-level [store derivation]) and [`nix-store
--realise`](https://docs.lix.systems/manual/lix/stable/command-ref/nix-store/realise.html) (to build the store
derivation).

[store derivation]: ../glossary.md#gloss-store-derivation

> **Warning**
>
> The result of the build is automatically registered as a root of the
> Nix garbage collector. This root disappears automatically when the
> `result` symlink is deleted or renamed. So don’t rename the symlink.

## Related cairns

- [[nix-reference]]
