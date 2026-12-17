+++
name = "nix-lib-strings-namefromurl"
description = "lib.strings.nameFromURL -- Extract name and version from a URL as shown in the examples."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-namefromurl", "lib-namefromurl"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.nameFromURL

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2156` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.nameFromURL`

noogle: https://noogle.dev/f/lib/strings/nameFromURL/

Extract name and version from a URL as shown in the examples.

Separator `sep` is used to determine the end of the extension.

# Inputs

`url`
: 1\. Function argument

`sep`
: 2\. Function argument

# Type

```
nameFromURL :: String -> String
```

# Examples
:::{.example}
## `lib.strings.nameFromURL` usage example

```nix
nameFromURL "https://nixos.org/releases/nix/nix-1.7/nix-1.7-x86_64-linux.tar.bz2" "-"
=> "nix"
nameFromURL "https://nixos.org/releases/nix/nix-1.7/nix-1.7-x86_64-linux.tar.bz2" "_"
=> "nix-1.7-x86"
```

:::
