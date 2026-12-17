+++
name = "nix-lib-generators-mkkeyvaluedefault"
description = "lib.generators.mkKeyValueDefault -- Generate a line of key `k` and value `v`, separated by character `sep`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-generators-mkkeyvaluedefault"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.generators.mkKeyValueDefault

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/generators.nix:163` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/generators/mkKeyValueDefault/

Generate a line of key `k` and value `v`, separated by
character `sep`. If `sep` appears in `k`, it is escaped.
Helper for syntaxes with different separators.

`mkValueString` specifies how values should be formatted.

```nix
mkKeyValueDefault {} ":" "f:oo" "bar"
> "f\:oo:bar"
```

# Inputs

Structured function argument
: mkValueString (optional, default: `mkValueStringDefault {}`)
  : Function to convert values to strings

`sep`

: 2\. Function argument

`k`

: 3\. Function argument

`v`

: 4\. Function argument
