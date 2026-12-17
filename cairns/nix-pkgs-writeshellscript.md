+++
name = "nix-pkgs-writeshellscript"
description = "pkgs.writeShellScript -- or https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-text-writing Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-writeshellscript"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.writeShellScript

source: https://noogle.dev/f/pkgs/writeShellScript/ (fetched 2026-12-08T04:12:28Z, noogle's nixpkgs master, not the pin this reference was generated from)

### writeShellScript

## pkgs.writeShellScript

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

or https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-text-writing

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
writeShellScript =
    name: text:
    writeTextFile {
      inherit name;
      executable = true;
      text = ''
        #!${runtimeShell}
        ${text}
      '';
      checkPhase = ''
        ${stdenv.shellDryRun} "$target"
      '';
    };

```
