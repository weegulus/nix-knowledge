+++
name = "nix-lib-strings-toshellvar"
description = "lib.strings.toShellVar -- Translate a Nix value into a shell variable declaration, with proper escaping."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-toshellvar", "lib-toshellvar"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.toShellVar

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1369` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.toShellVar`

noogle: https://noogle.dev/f/lib/strings/toShellVar/

Translate a Nix value into a shell variable declaration, with proper escaping.

The value can be a string (mapped to a regular variable), a list of strings
(mapped to a Bash-style array) or an attribute set of strings (mapped to a
Bash-style associative array). Note that "string" includes string-coercible
values like paths or derivations.

Strings are translated into POSIX sh-compatible code; lists and attribute sets
assume a shell that understands Bash syntax (e.g. Bash or ZSH).

# Inputs

`name`
: 1\. Function argument

`value`
: 2\. Function argument

# Type

```
toShellVar :: String -> (String | [String] | { [String] :: String }) -> String
```

# Examples
:::{.example}
## `lib.strings.toShellVar` usage example

```nix
''
  ${toShellVar "foo" "some string"}
  [[ "$foo" == "some string" ]]
''
```

:::
