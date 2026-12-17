---
source: cairns/nixpkgs-man-build-helpers-images-ocitools.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-images-ocitools

> nixpkgs manual, build-helpers/images/ocitools.section.md: pkgs.ociTools -- `pkgs.ociTools` is a set of functions for creating runtime container bundles according to the OCI runtime specification v1.0.0.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/images/ocitools.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-pkgs-ociTools

# pkgs.ociTools {#sec-pkgs-ociTools}

`pkgs.ociTools` is a set of functions for creating runtime container bundles according to the [OCI runtime specification v1.0.0](https://github.com/opencontainers/runtime-spec/blob/v1.0.0/spec.md).
It makes no assumptions about the container runner you choose to use to run the created container.

The set of functions in `pkgs.ociTools` currently does not handle the [OCI image specification](https://github.com/opencontainers/image-spec).

At a high level, an OCI implementation would download an OCI Image then unpack that image into an OCI Runtime filesystem bundle.
At this point, the OCI Runtime Bundle would be run by an OCI Runtime.
`pkgs.ociTools` provides utilities to create OCI Runtime bundles.

## Related cairns

- [[nix-reference]]
