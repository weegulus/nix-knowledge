+++
name = "nix-lib-attrsets-showattrpath"
description = "lib.attrsets.showAttrPath -- Turns a list of strings into a human-readable description of those strings represented as an attribute path."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-showattrpath", "lib-showattrpath"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.showAttrPath

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1891` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.showAttrPath`

noogle: https://noogle.dev/f/lib/attrsets/showAttrPath/

Turns a list of strings into a human-readable description of those
strings represented as an attribute path. The result of this function is
not intended to be machine-readable.
Create a new attribute set with `value` set at the nested attribute location specified in `attrPath`.

# Inputs

`path`

: Attribute path to render to a string

# Type

```
showAttrPath :: [String] -> String
```

# Examples
:::{.example}
## `lib.attrsets.showAttrPath` usage example

```nix
showAttrPath [ "foo" "10" "bar" ]
=> "foo.\"10\".bar"
showAttrPath []
=> "<root attribute path>"
```

:::
