+++
name = "nix-lib-generators-topretty"
description = "lib.generators.toPretty -- Pretty print a value, akin to `builtins.trace`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-generators-topretty"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.generators.toPretty

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/generators.nix:550` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/generators/toPretty/

Pretty print a value, akin to `builtins.trace`.

Should probably be a builtin as well.

The pretty-printed string should be suitable for rendering default values
in the NixOS manual. In particular, it should be as close to a valid Nix expression
as possible.

# Inputs

Structured function argument
: allowPrettyValues
  : If this option is true, attrsets like `{ __pretty = fn; val = …; }`
    will use `fn` to convert `val` to a pretty printed representation.
    (This means `fn` is type `Val -> String`.)
: multiline
  : If this option is true, the output is indented with newlines for attribute sets and lists
: indent
  : Initial indentation level

Value
: The value to be pretty printed
