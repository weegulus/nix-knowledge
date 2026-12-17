---
source: cairns/nix-pkgs-dotnetcorepackages-builddotnetsdk.md
tags: [nix-ref-generated, nix-ref-noogle, pkgs-dotnetcorepackages-builddotnetsdk]
type: reference
status: active
verified: 2026-12-08
---

> pkgs.dotnetCorePackages.buildDotnetSdk -- buildDotnetSdk pkgs.dotnetCorePackages.buildDotnetSdk Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!

# pkgs.dotnetCorePackages.buildDotnetSdk

source: https://noogle.dev/f/pkgs/dotnetCorePackages/buildDotnetSdk/ (fetched 2026-12-08T04:00:13Z, noogle's nixpkgs master, not the pin this reference was generated from)

### buildDotnetSdk

## pkgs.dotnetCorePackages.buildDotnetSdk

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
version:
        import version {
          fetchNupkg = fetchNupkg.override { allowSdkPackages = true; };
          buildAspNetCore = attrs: buildDotnet (attrs // { type = "aspnetcore"; });
          buildNetRuntime = attrs: buildDotnet (attrs // { type = "runtime"; });
          buildNetSdk = attrs: buildDotnet (attrs // { type = "sdk"; });
        }

```

## Related cairns

- [[nix-reference]]
