+++
name = "nix-lib-types-coercedto"
description = "lib.types.coercedTo -- `types.coercedTo` *`from f to`* Type *`to`* or type *`from`* which will be coerced to type *`to`* using function *`f`* which takes an argument of type *`from`* and return a value of type *`to`*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-coercedto"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.coercedTo

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:2592` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/types/coercedTo/

`types.coercedTo` *`from f to`*

Type *`to`* or type *`from`* which will be coerced to type *`to`* using
function *`f`* which takes an argument of type *`from`* and return a
value of type *`to`*. Can be used to preserve backwards compatibility
of an option if its type was changed.
