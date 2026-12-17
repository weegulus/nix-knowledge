+++
name = "nix-lib-filesystem-locatedominatingfile"
description = "lib.filesystem.locateDominatingFile -- Find the first directory containing a file matching `pattern` upward from a given `file`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-filesystem-locatedominatingfile"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.filesystem.locateDominatingFile

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/filesystem.nix:193` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/filesystem/locateDominatingFile/

Find the first directory containing a file matching `pattern`
upward from a given `file`.
Returns `null` if no directories contain a file matching `pattern`.

# Inputs

`pattern`

: The pattern to search for

`file`

: The file to start searching upward from

# Type

```
locateDominatingFile :: RegExp -> Path -> ({ path :: Path; matches :: [MatchResults]; } | Null)
```
