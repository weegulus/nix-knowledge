+++
name = "nix-pkgs-dotnetcorepackages-mknugetdeps"
description = "pkgs.dotnetCorePackages.mkNugetDeps -- mkNugetDeps pkgs.dotnetCorePackages.mkNugetDeps Functor Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-dotnetcorepackages-mknugetdeps"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.dotnetCorePackages.mkNugetDeps

source: https://noogle.dev/f/pkgs/dotnetCorePackages/mkNugetDeps/ (fetched 2026-12-08T04:00:35Z, noogle's nixpkgs master, not the pin this reference was generated from)

### mkNugetDeps

## pkgs.dotnetCorePackages.mkNugetDeps

Functor

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

This is a Functor

Learn about functors

### Implementation

The following is the current implementation of this function.

```
{
    name,
    nugetDeps ? null,
    sourceFile ? null,
    installable ? false,
  }:
  (symlinkJoin {
    name = "${name}-nuget-deps";
    paths =
      let
        loadDeps =
          if nugetDeps != null then
            nugetDeps
          else if lib.hasSuffix ".nix" sourceFile then
            assert (lib.isPath sourceFile);
            import sourceFile
          else
            { fetchNuGet }: map fetchNuGet (lib.importJSON sourceFile);
      in
      loadDeps {
        fetchNuGet = args: fetchNupkg (args // { inherit installable; });
      };
  })
  // {
    inherit sourceFile;
  }

```
