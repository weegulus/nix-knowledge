+++
name = "nix-lib-strings-stringtocharacters"
description = "lib.strings.stringToCharacters -- Convert a string `s` to a list of characters (i.e."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-stringtocharacters", "lib-stringtocharacters"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.stringToCharacters

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:988` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.stringToCharacters`

noogle: https://noogle.dev/f/lib/strings/stringToCharacters/

Convert a string `s` to a list of characters (i.e. singleton strings).
This allows you to, e.g., map a function over each character.  However,
note that this will likely be horribly inefficient; Nix is not a
general purpose programming language. Complex string manipulations
should, if appropriate, be done in a derivation.
Also note that Nix treats strings as a list of bytes and thus doesn't
handle unicode.

# Inputs

`s`
: 1\. Function argument

# Type

```
stringToCharacters :: String -> [String]
```

# Examples
:::{.example}
## `lib.strings.stringToCharacters` usage example

```nix
stringToCharacters ""
=> [ ]
stringToCharacters "abc"
=> [ "a" "b" "c" ]
stringToCharacters "🦄"
=> [ "�" "�" "�" "�" ]
```

:::
