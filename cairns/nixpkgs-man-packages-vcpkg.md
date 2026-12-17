+++
name = "nixpkgs-man-packages-vcpkg"
description = "nixpkgs manual, packages/vcpkg.section.md: VCPKG -- The `vcpkg-tool` package has a wrapper around the `vcpkg` executable to avoid writing to the nix store."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/vcpkg.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-vcpkg

# VCPKG {#sec-vcpkg}

The `vcpkg-tool` package has a wrapper around the `vcpkg` executable to avoid writing to the nix store.
The wrapper will also be present in `vcpkg`, unless you specify `vcpkg.override { vcpkg-tool = vcpkg-tool-unwrapped; }`

The wrapper has been made in a way so that it will provide default cli arguments but tries not to interfere if the user provides the same arguments.
The arguments also have corresponding environment variables that can be used as an alternative way of overriding these paths.

Run the wrapper with the environment variable `NIX_VCPKG_DEBUG_PRINT_ENVVARS=true` to get a full list of corresponding environment variables.
