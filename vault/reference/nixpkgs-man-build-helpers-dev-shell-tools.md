---
source: cairns/nixpkgs-man-build-helpers-dev-shell-tools.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-dev-shell-tools

> nixpkgs manual, build-helpers/dev-shell-tools.chapter.md: Development Shell helpers -- The `nix-shell` command has popularized the concept of transient shell environments for development or testing purposes.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/dev-shell-tools.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#chap-devShellTools

# Development Shell helpers {#chap-devShellTools}

The `nix-shell` command has popularized the concept of transient shell environments for development or testing purposes.
<!--
  We should try to document the product, not its development process in the Nixpkgs manual,
  but *something* needs to be said to provide context for this library.
  This is the most future proof sentence I could come up with while Nix itself does not yet make use of this.
  Relevant is the current status of the devShell attribute "project": https://github.com/NixOS/nix/issues/7501
  -->
However, `nix-shell` is not the only way to create such environments, and even `nix-shell` itself can indirectly benefit from this library.

This library provides a set of functions that help create such environments.

## Related cairns

- [[nix-reference]]
