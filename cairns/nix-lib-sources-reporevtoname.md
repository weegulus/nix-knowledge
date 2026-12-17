+++
name = "nix-lib-sources-reporevtoname"
description = "lib.sources.repoRevToName -- \"full\" -> name everything as \"${repo}-${rev}-${fetcher}-source\" Noogle detected Aliases - lib.repoRevToName Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-sources-reporevtoname", "lib-reporevtoname"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.sources.repoRevToName

source: https://noogle.dev/f/lib/sources/repoRevToName/ (fetched 2026-12-08T03:46:20Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.repoRevToName`

### repoRevToName

## lib.sources.repoRevToName

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

"full" -> name everything as "${repo}-${rev}-${fetcher}-source"

##### Noogle detected

### Aliases

- lib.repoRevToName

### Implementation

The following is the current implementation of this function.

```
repoRevToName =
    kind:
    # match on `kind` first to minimize the thunk
    if kind == "source" then
      (
        repo: rev: suffix:
        "source"
      )
    else if kind == "versioned" then
      (
        repo: rev: suffix:
        repoRevToNameFull repo rev null
      )
    else if kind == "full" then
      repoRevToNameFull
    else
      throw "repoRevToName: invalid kind";

```
