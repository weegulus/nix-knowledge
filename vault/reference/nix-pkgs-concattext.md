---
source: cairns/nix-pkgs-concattext.md
tags: [nix-ref-generated, nix-ref-noogle, pkgs-concattext]
type: reference
status: active
verified: 2026-12-08
---

> pkgs.concatText -- Writes a text file to nix store with no optional parameters available.

# pkgs.concatText

source: https://noogle.dev/f/pkgs/concatText/ (fetched 2026-12-08T03:59:02Z, noogle's nixpkgs master, not the pin this reference was generated from)

### concatText

## pkgs.concatText

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Writes a text file to nix store with no optional parameters available.

### Example

Writes contents of files to `/nix/store/<store path>`:

```
concatText "my-file" [ file1 file2 ]

```

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
concatText = name: files: concatTextFile { inherit name files; };

```

## Related cairns

- [[nix-reference]]
