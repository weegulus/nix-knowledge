+++
name = "nix-lib-strings-versionolder"
description = "lib.strings.versionOlder -- Returns true if string `v1` denotes a version older than `v2`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-versionolder", "lib-versionolder"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.versionOlder

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2018` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.versionOlder`

noogle: https://noogle.dev/f/lib/strings/versionOlder/

Returns true if string `v1` denotes a version older than `v2`.

# Inputs

`v1`
: 1\. Function argument

`v2`
: 2\. Function argument

# Type

```
versionOlder :: String -> String -> Bool
```

# Examples
:::{.example}
## `lib.strings.versionOlder` usage example

```nix
versionOlder "1.1" "1.2"
=> true
versionOlder "1.1" "1.1"
=> false
```

:::
