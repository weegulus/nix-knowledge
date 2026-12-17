---
source: cairns/nixpkgs-man-build-helpers-images-makediskimage-on-bit-to-bit-reproducibility.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-images-makediskimage-on-bit-to-bit-reproducibility

> nixpkgs manual, build-helpers/images/makediskimage.section.md: On bit-to-bit reproducibility -- Images are NOT deterministic.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/images/makediskimage.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-make-disk-image-features-reproducibility

### On bit-to-bit reproducibility {#sec-make-disk-image-features-reproducibility}

Images are **NOT** deterministic. Please do not hesitate to try to fix this. Sources of non-determinism are (not exhaustive):

- bootloader installation has timestamps
- SQLite Nix store database contains registration times
- `/etc/shadow` is in a non-deterministic order

A `deterministic` flag is available for best efforts determinism.

## Related cairns

- [[nix-reference]]
