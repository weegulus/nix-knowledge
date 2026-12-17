---
source: cairns/nixpkgs-man-build-helpers-images-dockertools-binsh.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-images-dockertools-binsh

> nixpkgs manual, build-helpers/images/dockertools.section.md: binSh -- This provides a `/bin/sh` link to the `bash` binary from the `bash` package.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/images/dockertools.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sssec-pkgs-dockerTools-helpers-binSh

### binSh {#sssec-pkgs-dockerTools-helpers-binSh}

This provides a `/bin/sh` link to the `bash` binary from the `bash` package.
Because of this, it supports cases such as running a command interactively in a container (for example by running `docker container run -it <image_name>`).

## Related cairns

- [[nix-reference]]
