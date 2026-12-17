---
source: cairns/nix-pkgs-dockertools-buildimagewithnixdb.md
tags: [nix-ref-generated, nix-ref-noogle, pkgs-dockertools-buildimagewithnixdb]
type: reference
status: active
verified: 2026-12-08
---

> pkgs.dockerTools.buildImageWithNixDb -- TODO: add the dependencies of the config json.

# pkgs.dockerTools.buildImageWithNixDb

source: https://noogle.dev/f/pkgs/dockerTools/buildImageWithNixDb/ (fetched 2026-12-08T03:59:41Z, noogle's nixpkgs master, not the pin this reference was generated from)

### buildImageWithNixDb

## pkgs.dockerTools.buildImageWithNixDb

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

TODO: add the dependencies of the config json.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
buildImageWithNixDb = args: buildImage (args // { includeNixDB = true; });

```

## Related cairns

- [[nix-reference]]
