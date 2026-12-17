+++
name = "nixpkgs-man-build-helpers-dev-shell-tools-devshelltools-unstructuredderivationinputenv"
description = "nixpkgs manual, build-helpers/dev-shell-tools.chapter.md: `devShellTools.unstructuredDerivationInputEnv` -- Convert a set of derivation attributes (as would be passed to [`derivation`]) to a set of environment variables that can be used in a shell script."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/dev-shell-tools.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-devShellTools-unstructuredDerivationInputEnv

## `devShellTools.unstructuredDerivationInputEnv` {#sec-devShellTools-unstructuredDerivationInputEnv}

Convert a set of derivation attributes (as would be passed to [`derivation`]) to a set of environment variables that can be used in a shell script.
This function does not support `__structuredAttrs`, but does support `passAsFile`.

:::{.example}
