+++
name = "nix-lib-sources-pathisgitrepo"
description = "lib.sources.pathIsGitRepo -- pathIsGitRepo lib.sources.pathIsGitRepo Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-sources-pathisgitrepo", "lib-pathisgitrepo"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.sources.pathIsGitRepo

source: https://noogle.dev/f/lib/sources/pathIsGitRepo/ (fetched 2026-12-08T03:46:18Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.pathIsGitRepo`

### pathIsGitRepo

## lib.sources.pathIsGitRepo

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.pathIsGitRepo

### Implementation

The following is the current implementation of this function.

```
path: (_commitIdFromGitRepoOrError path) ? value

```
