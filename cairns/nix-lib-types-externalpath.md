+++
name = "nix-lib-types-externalpath"
description = "lib.types.externalPath -- A path that is not contained in the Nix store."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-externalpath"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.externalPath

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:941` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

A path that is not contained in the Nix store. Typical use cases are:
secrets, password or any other external file.

::: {.warning}
This type only validates that the path is not *currently* in the Nix store.
It does NOT prevent the value from being copied to the store later when:
- Referenced in a derivation
- Used in certain path operations (e.g., `${path}` interpolation)
- Passed to functions that copy to the store

Users must still be careful about how they reference these paths.
:::
