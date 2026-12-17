+++
name = "nix-lib-strings-intersperse"
description = "lib.strings.intersperse -- Place an element between each element of a list Inputs `separator` : Separator to add between elements `list` : Input list Type"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-intersperse", "lib-intersperse"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.intersperse

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:207` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.intersperse`

noogle: https://noogle.dev/f/lib/strings/intersperse/

Place an element between each element of a list

# Inputs

`separator`
: Separator to add between elements

`list`
: Input list

# Type

```
intersperse :: a -> [a] -> [a]
```

# Examples
:::{.example}
## `lib.strings.intersperse` usage example

```nix
intersperse "/" ["usr" "local" "bin"]
=> ["usr" "/" "local" "/" "bin"].
```

:::
