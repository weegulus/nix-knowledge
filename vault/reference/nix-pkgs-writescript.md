---
source: cairns/nix-pkgs-writescript.md
tags: [nix-ref-generated, nix-ref-noogle, pkgs-writescript]
type: reference
status: active
verified: 2026-12-08
---

> pkgs.writeScript -- or https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-text-writing Noogle detected Implementation The following is the current implementation of this function.

# pkgs.writeScript

source: https://noogle.dev/f/pkgs/writeScript/ (fetched 2026-12-08T04:12:24Z, noogle's nixpkgs master, not the pin this reference was generated from)

### writeScript

## pkgs.writeScript

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

or https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-text-writing

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
writeScript =
    name: text:
    writeTextFile {
      inherit name text;
      executable = true;
    };

```

## Related cairns

- [[nix-reference]]
