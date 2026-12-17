+++
name = "nix-lib-debug-testalltrue"
description = "lib.debug.testAllTrue -- Create a test assuming that list elements are `true`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-debug-testalltrue", "lib-testalltrue"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.debug.testAllTrue

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/debug.nix:682` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.testAllTrue`

noogle: https://noogle.dev/f/lib/debug/testAllTrue/

Create a test assuming that list elements are `true`.

# Inputs

`expr`

: 1\. Function argument

# Examples
:::{.example}
## `lib.debug.testAllTrue` usage example

```nix
{ testX = allTrue [ true ]; }
```

:::
