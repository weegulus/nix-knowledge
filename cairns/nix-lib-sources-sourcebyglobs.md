+++
name = "nix-lib-sources-sourcebyglobs"
description = "lib.sources.sourceByGlobs -- Filter a source tree by a list of doublestar-style glob patterns, returning a source that only contains paths matching at least one pattern."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-sources-sourcebyglobs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.sources.sourceByGlobs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/sources.nix:588` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/sources/sourceByGlobs/

Filter a source tree by a list of doublestar-style glob patterns,
returning a source that only contains paths matching at least one
pattern. `*` matches a single path component, and `**` matches any
number of components.

# Inputs

`src`

: The source tree to filter.

`patterns`

: List of glob patterns to include, e.g. `[ "*.py" "src/**" ]`.
  A leading `**` (e.g. `**\/*.py` for all `.py` files at any depth)
  is also supported; the `\` here is just a Nix string escape used
  to avoid closing this comment.

# Examples
:::{.example}
## `sourceByGlobs` usage example

- Include everything under a subdirectory
```nix
src = sourceByGlobs ./. [ "src/**" "tests/**" ]
```

- Include all .py files in root directory only
```nix
src = sourceByGlobs ./. [ "*.py" ]
```

:::
