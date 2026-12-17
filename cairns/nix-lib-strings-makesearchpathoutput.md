+++
name = "nix-lib-strings-makesearchpathoutput"
description = "lib.strings.makeSearchPathOutput -- Construct a Unix-style search path by appending the given `subDir` to the specified `output` of each of the packages."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-makesearchpathoutput", "lib-makesearchpathoutput"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.makeSearchPathOutput

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:637` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.makeSearchPathOutput`

noogle: https://noogle.dev/f/lib/strings/makeSearchPathOutput/

Construct a Unix-style search path by appending the given
`subDir` to the specified `output` of each of the packages.

If no output by the given name is found, fallback to `.out` and then to
the default.

# Inputs

`output`
: Package output to use

`subDir`
: Directory name to append

`pkgs`
: List of packages

# Type

```
makeSearchPathOutput :: String -> String -> [Derivation] -> String
```

# Examples
:::{.example}
## `lib.strings.makeSearchPathOutput` usage example

```nix
makeSearchPathOutput "dev" "bin" [ pkgs.openssl pkgs.zlib ]
=> "/nix/store/9rz8gxhzf8sw4kf2j2f1grr49w8zx5vj-openssl-1.0.1r-dev/bin:/nix/store/wwh7mhwh269sfjkm6k5665b5kgp7jrk2-zlib-1.2.8/bin"
```

:::
