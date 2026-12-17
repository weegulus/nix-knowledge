+++
name = "nix-lib-strings-escapeurl"
description = "lib.strings.escapeURL -- Escape the `string` so it can be safely placed inside a URL query."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-escapeurl", "lib-escapeurl"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.escapeURL

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1148` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.escapeURL`

noogle: https://noogle.dev/f/lib/strings/escapeURL/

Escape the `string` so it can be safely placed inside a URL
query.

# Inputs

`string`
: 1\. Function argument

# Type

```
escapeURL :: String -> String
```

# Examples
:::{.example}
## `lib.strings.escapeURL` usage example

```nix
escapeURL "foo/bar baz"
=> "foo%2Fbar%20baz"
```

:::
