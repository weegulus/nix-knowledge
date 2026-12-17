+++
name = "nix-pkgs-writeclosure"
description = "pkgs.writeClosure -- See https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-writeClosure Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-writeclosure"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.writeClosure

source: https://noogle.dev/f/pkgs/writeClosure/ (fetched 2026-12-08T04:12:21Z, noogle's nixpkgs master, not the pin this reference was generated from)

### writeClosure

## pkgs.writeClosure

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

See https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-writeClosure

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
writeClosure =
    paths:
    runCommand "runtime-deps"
      {
        # Get the cleaner exportReferencesGraph interface
        __structuredAttrs = true;
        exportReferencesGraph.graph = paths;
        nativeBuildInputs = [ jq ];
      }
      ''
        jq -r ".graph | map(.path) | sort | .[]" "$NIX_ATTRS_JSON_FILE" > "$out"
      '';

```
