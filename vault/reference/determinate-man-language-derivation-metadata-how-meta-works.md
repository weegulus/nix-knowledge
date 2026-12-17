---
source: cairns/determinate-man-language-derivation-metadata-how-meta-works.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-language-derivation-metadata-how-meta-works

> determinate 3.24.5-main.59ec5e4 manual, language/derivation-metadata.md: How `__meta` works -- - `__meta` must be an attribute set.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/language/derivation-metadata.md`

## How `__meta` works

- `__meta` must be an attribute set.
  Nix converts it to JSON the same way that [`builtins.toJSON`](./builtins.md#builtins-toJSON) does.
- `__meta` isn't part of the derivation.
  Nix doesn't pass it to the builder, and it has no effect on the derivation's store path, so changing the metadata doesn't cause a rebuild.
- Two derivations that differ only in `__meta` are considered the same derivation.
  Nix keeps the metadata from whichever one it records first.
- Nix records metadata in an output's provenance only when it builds that output.
  It doesn't update the provenance of outputs that already exist, such as outputs that were built earlier or substituted from a binary cache.
- Nix evaluates `__meta` in full when it instantiates the derivation.
  Every value inside it must evaluate without errors, even ones nothing else uses.
- `__meta` can't contain [string context](./string-context.md).
  That rules out paths and strings that refer to store paths, such as `"${pkgs.hello}"`.

## Related cairns

- [[nix-reference]]
