+++
name = "nix-pkgs-emacspackages-trivialbuild-extenddrvargs"
description = "pkgs.emacsPackages.trivialBuild.extendDrvArgs -- extendDrvArgs pkgs.emacsPackages.trivialBuild.extendDrvArgs Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-emacspackages-trivialbuild-extenddrvargs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.emacsPackages.trivialBuild.extendDrvArgs

source: https://noogle.dev/f/pkgs/emacsPackages/trivialBuild/extendDrvArgs/ (fetched 2026-12-08T04:02:15Z, noogle's nixpkgs master, not the pin this reference was generated from)

### extendDrvArgs

## pkgs.emacsPackages.trivialBuild.extendDrvArgs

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
finalAttrs:

    args:

    {
      buildPhase =
        args.buildPhase or ''
          runHook preBuild

          # This is modified from stdenv buildPhase. foundMakefile is used in stdenv checkPhase.
          if [[ ! ( -z "''${makeFlags-}" && -z "''${makefile:-}" && ! ( -e Makefile || -e makefile || -e GNUmakefile ) ) ]]; then
            foundMakefile=1
          fi

          emacs -l package -f package-initialize \
            --eval "(setq byte-compile-debug ${if finalAttrs.ignoreCompilationError then "nil" else "t"})" \
            --eval "(setq byte-compile-error-on-warn ${
              if finalAttrs.turnCompilationWarningToError then "t" else "nil"
            })" \
            -L . --batch -f batch-byte-compile *.el

          runHook postBuild
        '';

      installPhase =
        args.installPhase or ''
          runHook preInstall

          LISPDIR=$out/share/emacs/site-lisp
          install -d $LISPDIR
          install *.el *.elc $LISPDIR

          runHook postInstall
        '';
    }

```
