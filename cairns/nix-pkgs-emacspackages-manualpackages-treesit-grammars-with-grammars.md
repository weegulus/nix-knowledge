+++
name = "nix-pkgs-emacspackages-manualpackages-treesit-grammars-with-grammars"
description = "pkgs.emacsPackages.manualPackages.treesit-grammars.with-grammars -- treesit-grammars.with-grammars (p: [ p.tree-sitter-bash p.tree-sitter-c ..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-emacspackages-manualpackages-treesit-grammars-with-grammars", "pkgs-emacspackages-treesit-grammars-with-grammars"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.emacsPackages.manualPackages.treesit-grammars.with-grammars

source: https://noogle.dev/f/pkgs/emacsPackages/manualPackages/treesit-grammars/with-grammars/ (fetched 2026-12-08T04:01:33Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `pkgs.emacsPackages.treesit-grammars.with-grammars`

### with-grammars

## pkgs.emacsPackages.manualPackages.treesit-grammars.with-grammars

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

treesit-grammars.with-grammars (p: [ p.tree-sitter-bash p.tree-sitter-c ... ])

##### Noogle detected

### Aliases

- pkgs.emacsPackages.treesit-grammars.with-grammars

### Implementation

The following is the current implementation of this function.

```
with-grammars = fn: grammarPackage (fn pkgs.tree-sitter-grammars.derivations);

```
