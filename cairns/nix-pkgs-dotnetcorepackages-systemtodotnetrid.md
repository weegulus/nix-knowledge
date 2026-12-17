+++
name = "nix-pkgs-dotnetcorepackages-systemtodotnetrid"
description = "pkgs.dotnetCorePackages.systemToDotnetRid -- Convert a \"stdenv.hostPlatform.system\" to a dotnet RID Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-dotnetcorepackages-systemtodotnetrid"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.dotnetCorePackages.systemToDotnetRid

source: https://noogle.dev/f/pkgs/dotnetCorePackages/systemToDotnetRid/ (fetched 2026-12-08T04:00:49Z, noogle's nixpkgs master, not the pin this reference was generated from)

### systemToDotnetRid

## pkgs.dotnetCorePackages.systemToDotnetRid

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Convert a "stdenv.hostPlatform.system" to a dotnet RID

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
systemToDotnetRid =
          system: runtimeIdentifierMap.${system} or (throw "unsupported platform ${system}");

```
