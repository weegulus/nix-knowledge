+++
name = "nix-lib-sources-sourcebyregex"
description = "lib.sources.sourceByRegex -- Filter sources by a list of regular expressions."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-sources-sourcebyregex", "lib-sourcebyregex"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.sources.sourceByRegex

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/sources.nix:239` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.sourceByRegex`

noogle: https://noogle.dev/f/lib/sources/sourceByRegex/

Filter sources by a list of regular expressions.

# Inputs

`src`

: 1\. Function argument

`regexes`

: 2\. Function argument

# Examples
:::{.example}
## `sourceByRegex` usage example

```nix
src = sourceByRegex ./my-subproject [".*\\.py$" "^database\\.sql$"]
```

:::
