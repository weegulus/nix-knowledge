---
source: cairns/nixpkgs-man-stdenv-meta-license.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-stdenv-meta-license

> nixpkgs manual, stdenv/meta.chapter.md: `license` -- The license, or licenses, for the package.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/stdenv/meta.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#var-meta-license

### `license` {#var-meta-license}

The license, or licenses, for the package.
The following are all valid examples:

- Single license covering the entire package: `lib.licenses.gpl3Only`.
- Multiple licenses covering the same part of a package, where users can select which to use: `with lib.licenses; OR [ mit asl20 ]`.
- Multiple licenses covering a package, where users are bound by the obligations of all: `with lib.licenses; AND [ bsd3 cc0 ]`.
  - This applies when the package directly incorporates code under another license.

These compound licenses may also be combined within each other: `with lib.licenses; AND [ (OR [ mit asl20 ]) gpl3Plus ]`.
See [Multiple Licenses](#sec-meta-license-multiple) for the full set of license operators.

The list of valid licenses is defined in [`nixpkgs/lib/licenses/licenses.nix`](https://github.com/NixOS/nixpkgs/blob/master/lib/licenses/licenses.nix).
See [Licenses](#sec-meta-license) for additional generic values.
Custom licenses may be specified directly in the `license` field, using the `lib.licenses.mkLicense` function.
This should only be done when the license doesn't have an SPDX identifier and is unlikely to be useful for other packages.

## Related cairns

- [[nix-reference]]
