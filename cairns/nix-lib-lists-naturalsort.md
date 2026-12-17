+++
name = "nix-lib-lists-naturalsort"
description = "lib.lists.naturalSort -- Sort list using \"Natural sorting\"."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-naturalsort", "lib-naturalsort"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.naturalSort

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1486` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.naturalSort`

noogle: https://noogle.dev/f/lib/lists/naturalSort/

Sort list using "Natural sorting".
Numeric portions of strings are sorted in numeric order.

# Inputs

`lst`

: 1\. Function argument

# Type

```
naturalSort :: [String] -> [String]
```

# Examples
:::{.example}
## `lib.lists.naturalSort` usage example

```nix
naturalSort ["disk11" "disk8" "disk100" "disk9"]
=> ["disk8" "disk9" "disk11" "disk100"]
naturalSort ["10.46.133.149" "10.5.16.62" "10.54.16.25"]
=> ["10.5.16.62" "10.46.133.149" "10.54.16.25"]
naturalSort ["v0.2" "v0.15" "v0.0.9"]
=> [ "v0.0.9" "v0.2" "v0.15" ]
```

:::
