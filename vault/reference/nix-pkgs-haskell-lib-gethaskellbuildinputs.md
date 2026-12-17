---
source: cairns/nix-pkgs-haskell-lib-gethaskellbuildinputs.md
tags: [nix-ref-generated, nix-ref-noogle, pkgs-haskell-lib-gethaskellbuildinputs]
type: reference
status: active
verified: 2026-12-08
---

> pkgs.haskell.lib.getHaskellBuildInputs -- package.

# pkgs.haskell.lib.getHaskellBuildInputs

source: https://noogle.dev/f/pkgs/haskell/lib/getHaskellBuildInputs/ (fetched 2026-12-08T04:05:18Z, noogle's nixpkgs master, not the pin this reference was generated from)

### getHaskellBuildInputs

## pkgs.haskell.lib.getHaskellBuildInputs

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

package.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
getHaskellBuildInputs = p: (getBuildInputs p).haskellBuildInputs;

```

## Related cairns

- [[nix-reference]]
