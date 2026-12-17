---
source: cairns/nixpkgs-man-build-helpers-special-mkshell-building-the-shell.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-special-mkshell-building-the-shell

> nixpkgs manual, build-helpers/special/mkshell.section.md: Building the shell -- This derivation output will contain a text file that contains a reference to all the build inputs.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/mkshell.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-pkgs-mkShell-building

## Building the shell {#sec-pkgs-mkShell-building}

This derivation output will contain a text file that contains a reference to
all the build inputs. This is useful in CI where we want to make sure that
every derivation, and its dependencies, build properly. Or when creating a GC
root so that the build dependencies don't get garbage-collected.

## Related cairns

- [[nix-reference]]
