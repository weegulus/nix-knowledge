+++
name = "nix-lib-strings-makesearchpath"
description = "lib.strings.makeSearchPath -- Construct a Unix-style, colon-separated search path consisting of the given `subDir` appended to each of the given paths."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-makesearchpath", "lib-makesearchpath"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.makeSearchPath

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:592` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.makeSearchPath`

noogle: https://noogle.dev/f/lib/strings/makeSearchPath/

Construct a Unix-style, colon-separated search path consisting of
the given `subDir` appended to each of the given paths.

# Inputs

`subDir`
: Directory name to append

`paths`
: List of base paths

# Type

```
makeSearchPath :: String -> [String] -> String
```

# Examples
:::{.example}
## `lib.strings.makeSearchPath` usage example

```nix
makeSearchPath "bin" ["/root" "/usr" "/usr/local"]
=> "/root/bin:/usr/bin:/usr/local/bin"
makeSearchPath "bin" [""]
=> "/bin"
```

:::
