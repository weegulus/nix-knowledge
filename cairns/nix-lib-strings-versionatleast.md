+++
name = "nix-lib-strings-versionatleast"
description = "lib.strings.versionAtLeast -- Returns true if string `v1` denotes a version equal to or newer than `v2`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-versionatleast", "lib-versionatleast"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.versionAtLeast

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2052` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.versionAtLeast`

noogle: https://noogle.dev/f/lib/strings/versionAtLeast/

Returns true if string `v1` denotes a version equal to or newer than `v2`.

# Inputs

`v1`
: 1\. Function argument

`v2`
: 2\. Function argument

# Type

```
versionAtLeast :: String -> String -> Bool
```

# Examples
:::{.example}
## `lib.strings.versionAtLeast` usage example

```nix
versionAtLeast "1.1" "1.0"
=> true
versionAtLeast "1.1" "1.1"
=> true
versionAtLeast "1.1" "1.2"
=> false
```

:::
