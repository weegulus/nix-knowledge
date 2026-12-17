+++
name = "nix-lib-strings-escapexml"
description = "lib.strings.escapeXML -- Escapes a string `s` such that it is safe to include verbatim in an XML document."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-escapexml", "lib-escapexml"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.escapeXML

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1550` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.escapeXML`

noogle: https://noogle.dev/f/lib/strings/escapeXML/

Escapes a string `s` such that it is safe to include verbatim in an XML
document.

# Inputs

`s`
: 1\. Function argument

# Type

```
escapeXML :: String -> String
```

# Examples
:::{.example}
## `lib.strings.escapeXML` usage example

```nix
escapeXML ''"test" 'test' < & >''
=> "&quot;test&quot; &apos;test&apos; &lt; &amp; &gt;"
```

:::
