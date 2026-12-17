+++
name = "nix-pkgs-writescriptbin"
description = "pkgs.writeScriptBin -- or https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-text-writing Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-writescriptbin"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.writeScriptBin

source: https://noogle.dev/f/pkgs/writeScriptBin/ (fetched 2026-12-08T04:12:26Z, noogle's nixpkgs master, not the pin this reference was generated from)

### writeScriptBin

## pkgs.writeScriptBin

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

or https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-text-writing

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
writeScriptBin =
    name: text:
    writeTextFile {
      inherit name text;
      executable = true;
      destination = "/bin/${name}";
      meta.mainProgram = name;
    };

```
