+++
name = "nix-pkgs-darwinminversionhook"
description = "pkgs.darwinMinVersionHook -- darwinMinVersionHook pkgs.darwinMinVersionHook Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-darwinminversionhook"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.darwinMinVersionHook

source: https://noogle.dev/f/pkgs/darwinMinVersionHook/ (fetched 2026-12-08T03:59:08Z, noogle's nixpkgs master, not the pin this reference was generated from)

### darwinMinVersionHook

## pkgs.darwinMinVersionHook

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
deploymentTarget:
    makeSetupHook {
      name = "darwin-deployment-target-hook-${deploymentTarget}";
      substitutions = {
        darwinMinVersionVariable = lib.escapeShellArg stdenv.hostPlatform.darwinMinVersionVariable;
        deploymentTarget = lib.escapeShellArg deploymentTarget;
      };
      meta.license = lib.licenses.mit;
    } ../os-specific/darwin/darwin-min-version-hook/setup-hook.sh

```
