+++
name = "nix-lib-sources-revortag"
description = "lib.sources.revOrTag -- Turn git `rev` and `tag` pair into a revision usable in `repoRevToName*`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-sources-revortag", "lib-revortag"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.sources.revOrTag

source: https://noogle.dev/f/lib/sources/revOrTag/ (fetched 2026-12-08T03:46:21Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.revOrTag`

### revOrTag

## lib.sources.revOrTag

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Turn git `rev` and `tag` pair into a revision usable in `repoRevToName*`.

##### Noogle detected

### Aliases

- lib.revOrTag

### Implementation

The following is the current implementation of this function.

```
revOrTag =
    rev: tag:
    if tag != null then
      tag
    else if rev != null then
      rev
    else
      "HEAD";

```
