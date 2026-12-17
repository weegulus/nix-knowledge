+++
name = "nix-lib-gvariant-mkdictionaryentry"
description = "lib.gvariant.mkDictionaryEntry -- Returns the GVariant dictionary entry from the given key and value."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-gvariant-mkdictionaryentry"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.gvariant.mkDictionaryEntry

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/gvariant.nix:316` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/gvariant/mkDictionaryEntry/

Returns the GVariant dictionary entry from the given key and value.

# Inputs

`name`

: The key of the entry

`value`

: The value of the entry

# Type

```
mkDictionaryEntry :: String -> Any -> GVariant
```

# Examples
:::{.example}
## `lib.gvariant.mkDictionaryEntry` usage example

```nix
# A dictionary describing an Epiphany’s search provider
[
  (lib.gvariant.mkDictionaryEntry "url" (lib.gvariant.mkVariant "https://duckduckgo.com/?q=%s&t=epiphany"))
  (lib.gvariant.mkDictionaryEntry "bang" (lib.gvariant.mkVariant "!d"))
  (lib.gvariant.mkDictionaryEntry "name" (lib.gvariant.mkVariant "DuckDuckGo"))
]
```

:::
