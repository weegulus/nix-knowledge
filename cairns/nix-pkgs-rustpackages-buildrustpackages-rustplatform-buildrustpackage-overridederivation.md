+++
name = "nix-pkgs-rustpackages-buildrustpackages-rustplatform-buildrustpackage-overridederivation"
description = "pkgs.rustPackages.buildRustPackages.rustPlatform.buildRustPackage.overrideDerivation -- overrideDerivation pkgs.rustPackages.buildRustPackages.rustPlatform.buildRustPackage.overrideDerivation Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-rustpackages-buildrustpackages-rustplatform-buildrustpackage-overridederivation", "pkgs-agdapackages-overridederivation", "pkgs-appimagetools-overridederivation", "pkgs-appimagetools-wrapappimage-constructdrv-overridederivation", "pkgs-beampackages-beampackages-buildmix-overridederivation", "pkgs-beampackages-beampackages-buildrebar3-overridederivation", "pkgs-beampackages-beampackages-mixrelease-overridederivation", "pkgs-beampackages-buildmix-overridederivation", "pkgs-beampackages-buildrebar3-overridederivation", "pkgs-beampackages-mixrelease-overridederivation", "pkgs-dhallpackages-overridederivation", "pkgs-dockertools-overridederivation", "pkgs-dotnetcorepackages-dotnet-10-overridederivation", "pkgs-dotnetcorepackages-dotnet-10-0-4xx-overridederivation", "pkgs-dotnetcorepackages-dotnet-11-overridederivation", "pkgs-dotnetcorepackages-dotnet-8-overridederivation", "pkgs-dotnetcorepackages-dotnet-9-overridederivation", "pkgs-dotnetcorepackages-fetchnupkg-overridederivation", "pkgs-dotnetcorepackages-mknugetdeps-overridederivation", "pkgs-dotnetcorepackages-overridederivation", "pkgs-elmpackages-overridederivation", "pkgs-emacspackages-eaf-overridederivation", "pkgs-emacspackages-elpabuild-overridederivation", "pkgs-emacspackages-elpadevelpackages-overridederivation", "pkgs-emacspackages-elpapackages-overridederivation", "pkgs-emacspackages-manualpackages-eaf-overridederivation", "pkgs-emacspackages-manualpackages-treesit-grammars-overridederivation", "pkgs-emacspackages-melpabuild-overridederivation", "pkgs-emacspackages-melpapackages-overridederivation", "pkgs-emacspackages-melpastablepackages-overridederivation", "pkgs-emacspackages-nongnudevelpackages-overridederivation", "pkgs-emacspackages-nongnupackages-overridederivation", "pkgs-emacspackages-overridederivation", "pkgs-emacspackages-treesit-grammars-overridederivation", "pkgs-emacspackages-trivialbuild-constructdrv-overridederivation", "pkgs-emacspackages-trivialbuild-overridederivation", "pkgs-gradle-packages-overridederivation", "pkgs-ocitools-overridederivation", "pkgs-python3packages-overridederivation", "pkgs-releasetools-overridederivation", "pkgs-rustpackages-rustplatform-buildrustpackage-overridederivation", "pkgs-stdenv-overridederivation", "pkgs-testers-overridederivation", "pkgs-testers-testbuildfailure-prime-overridederivation", "pkgs-testers-testequalarrayormap-overridederivation", "pkgs-vmtools-overridederivation", "pkgs-writers-overridederivation"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.rustPackages.buildRustPackages.rustPlatform.buildRustPackage.overrideDerivation

source: https://noogle.dev/f/pkgs/rustPackages/buildRustPackages/rustPlatform/buildRustPackage/overrideDerivation/ (fetched 2026-12-08T04:08:49Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `pkgs.agdaPackages.overrideDerivation`, `pkgs.appimageTools.overrideDerivation`, `pkgs.appimageTools.wrapAppImage.constructDrv.overrideDerivation`, `pkgs.beamPackages.beamPackages.buildMix.overrideDerivation`, `pkgs.beamPackages.beamPackages.buildRebar3.overrideDerivation`, `pkgs.beamPackages.beamPackages.mixRelease.overrideDerivation`, `pkgs.beamPackages.buildMix.overrideDerivation`, `pkgs.beamPackages.buildRebar3.overrideDerivation`, `pkgs.beamPackages.mixRelease.overrideDerivation`, `pkgs.dhallPackages.overrideDerivation`, `pkgs.dockerTools.overrideDerivation`, `pkgs.dotnetCorePackages.dotnet_10.overrideDerivation`, `pkgs.dotnetCorePackages.dotnet_10_0_4xx.overrideDerivation`, `pkgs.dotnetCorePackages.dotnet_11.overrideDerivation`, `pkgs.dotnetCorePackages.dotnet_8.overrideDerivation`, `pkgs.dotnetCorePackages.dotnet_9.overrideDerivation`, `pkgs.dotnetCorePackages.fetchNupkg.overrideDerivation`, `pkgs.dotnetCorePackages.mkNugetDeps.overrideDerivation`, `pkgs.dotnetCorePackages.overrideDerivation`, `pkgs.elmPackages.overrideDerivation`, `pkgs.emacsPackages.eaf.overrideDerivation`, `pkgs.emacsPackages.elpaBuild.overrideDerivation`, `pkgs.emacsPackages.elpaDevelPackages.overrideDerivation`, `pkgs.emacsPackages.elpaPackages.overrideDerivation`, `pkgs.emacsPackages.manualPackages.eaf.overrideDerivation`, `pkgs.emacsPackages.manualPackages.treesit-grammars.overrideDerivation`, `pkgs.emacsPackages.melpaBuild.overrideDerivation`, `pkgs.emacsPackages.melpaPackages.overrideDerivation`, `pkgs.emacsPackages.melpaStablePackages.overrideDerivation`, `pkgs.emacsPackages.nongnuDevelPackages.overrideDerivation`, `pkgs.emacsPackages.nongnuPackages.overrideDerivation`, `pkgs.emacsPackages.overrideDerivation`, `pkgs.emacsPackages.treesit-grammars.overrideDerivation`, `pkgs.emacsPackages.trivialBuild.constructDrv.overrideDerivation`, `pkgs.emacsPackages.trivialBuild.overrideDerivation`, `pkgs.gradle-packages.overrideDerivation`, `pkgs.ociTools.overrideDerivation`, `pkgs.python3Packages.overrideDerivation`, `pkgs.releaseTools.overrideDerivation`, `pkgs.rustPackages.rustPlatform.buildRustPackage.overrideDerivation`, `pkgs.stdenv.overrideDerivation`, `pkgs.testers.overrideDerivation`, `pkgs.testers.testBuildFailure'.overrideDerivation`, `pkgs.testers.testEqualArrayOrMap.overrideDerivation`, `pkgs.vmTools.overrideDerivation`, `pkgs.writers.overrideDerivation`

### overrideDerivation

## pkgs.rustPackages.buildRustPackages.rustPlatform.buildRustPackage.overrideDerivation

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- pkgs.agdaPackages.overrideDerivation
- pkgs.appimageTools.overrideDerivation
- pkgs.appimageTools.wrapAppImage.constructDrv.overrideDerivation
- pkgs.beamPackages.buildMix.overrideDerivation
- pkgs.beamPackages.buildRebar3.overrideDerivation
- pkgs.beamPackages.mixRelease.overrideDerivation
- pkgs.beamPackages.beamPackages.buildMix.overrideDerivation
- pkgs.beamPackages.beamPackages.buildRebar3.overrideDerivation
- pkgs.beamPackages.beamPackages.mixRelease.overrideDerivation
- pkgs.dhallPackages.overrideDerivation
- pkgs.dockerTools.overrideDerivation
- pkgs.dotnetCorePackages.overrideDerivation
- pkgs.dotnetCorePackages.dotnet_10.overrideDerivation
- pkgs.dotnetCorePackages.dotnet_10_0_4xx.overrideDerivation
- pkgs.dotnetCorePackages.dotnet_11.overrideDerivation
- pkgs.dotnetCorePackages.dotnet_8.overrideDerivation
- pkgs.dotnetCorePackages.dotnet_9.overrideDerivation
- pkgs.dotnetCorePackages.fetchNupkg.overrideDerivation
- pkgs.dotnetCorePackages.mkNugetDeps.overrideDerivation
- pkgs.elmPackages.overrideDerivation
- pkgs.emacsPackages.overrideDerivation
- pkgs.emacsPackages.eaf.overrideDerivation
- pkgs.emacsPackages.elpaBuild.overrideDerivation
- pkgs.emacsPackages.elpaDevelPackages.overrideDerivation
- pkgs.emacsPackages.elpaPackages.overrideDerivation
- pkgs.emacsPackages.melpaBuild.overrideDerivation
- pkgs.emacsPackages.melpaPackages.overrideDerivation
- pkgs.emacsPackages.melpaStablePackages.overrideDerivation
- pkgs.emacsPackages.nongnuDevelPackages.overrideDerivation
- pkgs.emacsPackages.nongnuPackages.overrideDerivation
- pkgs.emacsPackages.treesit-grammars.overrideDerivation
- pkgs.emacsPackages.trivialBuild.overrideDerivation
- pkgs.emacsPackages.manualPackages.eaf.overrideDerivation
- pkgs.emacsPackages.manualPackages.treesit-grammars.overrideDerivation
- pkgs.emacsPackages.trivialBuild.constructDrv.overrideDerivation
- pkgs.gradle-packages.overrideDerivation
- pkgs.ociTools.overrideDerivation
- pkgs.python3Packages.overrideDerivation
- pkgs.releaseTools.overrideDerivation
- pkgs.rustPackages.rustPlatform.buildRustPackage.overrideDerivation
- pkgs.stdenv.overrideDerivation
- pkgs.testers.overrideDerivation
- pkgs.testers.testBuildFailure'.overrideDerivation
- pkgs.testers.testEqualArrayOrMap.overrideDerivation
- pkgs.vmTools.overrideDerivation
- pkgs.writers.overrideDerivation

### Implementation

The following is the current implementation of this function.

```
fdrv: makeOverridable (mirrorArgs (args: overrideDerivation (f args) fdrv)) origArgs

```
