+++
name = "nix-lib-types-unique"
description = "lib.types.unique -- `types.unique` `{ message = m }` *`t`* Ensures that type *`t`* cannot be merged."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-unique"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.unique

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:1748` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/types/unique/

`types.unique` `{ message = m }` *`t`*

Ensures that type *`t`* cannot be merged. Prints the message *`m`*, after
the line `The option <option path> is defined multiple times.` and before
a list of definition locations.
