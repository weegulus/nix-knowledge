+++
name = "nix-lib-sources-cleansource"
description = "lib.sources.cleanSource -- Filters a source tree removing version control files and directories using `cleanSourceFilter`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-sources-cleansource", "lib-cleansource"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.sources.cleanSource

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/sources.nix:115` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.cleanSource`

noogle: https://noogle.dev/f/lib/sources/cleanSource/

Filters a source tree removing version control files and directories using `cleanSourceFilter`.

# Inputs

`src`

: 1\. Function argument

# Examples
:::{.example}
## `cleanSource` usage example

```nix
cleanSource ./.
```

:::
