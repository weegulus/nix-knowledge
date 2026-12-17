+++
name = "nix-pkgs-emacspackages-trivialbuild-constructdrv-extenddrvargs"
description = "pkgs.emacsPackages.trivialBuild.constructDrv.extendDrvArgs -- extendDrvArgs pkgs.emacsPackages.trivialBuild.constructDrv.extendDrvArgs Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-emacspackages-trivialbuild-constructdrv-extenddrvargs", "pkgs-emacspackages-elpabuild-constructdrv-extenddrvargs", "pkgs-emacspackages-melpabuild-constructdrv-extenddrvargs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.emacsPackages.trivialBuild.constructDrv.extendDrvArgs

source: https://noogle.dev/f/pkgs/emacsPackages/trivialBuild/constructDrv/extendDrvArgs/ (fetched 2026-12-08T04:02:09Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `pkgs.emacsPackages.elpaBuild.constructDrv.extendDrvArgs`, `pkgs.emacsPackages.melpaBuild.constructDrv.extendDrvArgs`

### extendDrvArgs

## pkgs.emacsPackages.trivialBuild.constructDrv.extendDrvArgs

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- pkgs.emacsPackages.elpaBuild.constructDrv.extendDrvArgs
- pkgs.emacsPackages.melpaBuild.constructDrv.extendDrvArgs

### Implementation

The following is the current implementation of this function.

```
finalAttrs:

    {
      buildInputs ? [ ],
      nativeBuildInputs ? [ ],
      packageRequires ? [ ],
      propagatedBuildInputs ? [ ],
      propagatedUserEnvPkgs ? [ ],
      postInstall ? "",
      meta ? { },
      turnCompilationWarningToError ? false,
      ignoreCompilationError ? false,
      ...
    }@args:

    {
      name = args.name or "emacs-${finalAttrs.pname}-${finalAttrs.version}";

      unpackCmd =
        args.unpackCmd or ''
          case "$curSrc" in
            *.el)
              if [ -f "$curSrc" ]; then
                # keep original source filename without the hash
                local filename=$(basename "$curSrc")
                filename="''${filename:33}"
                cp $curSrc $filename
                chmod +w $filename
                sourceRoot="."
              else
                _defaultUnpack "$curSrc"
              fi
              ;;
            *)
              _defaultUnpack "$curSrc"
              ;;
          esac
        '';

      inherit packageRequires;
      buildInputs = [ emacs ] ++ buildInputs;
      nativeBuildInputs = [
        emacs
        texinfo
      ]
      ++ nativeBuildInputs;
      propagatedBuildInputs = finalAttrs.packageRequires ++ propagatedBuildInputs;
      propagatedUserEnvPkgs = finalAttrs.packageRequires ++ propagatedUserEnvPkgs;

      strictDeps = args.strictDeps or true;
      __structuredAttrs = args.__structuredAttrs or true;

      inherit turnCompilationWarningToError ignoreCompilationError;

      meta = {
        broken = false;
        platforms = emacs.meta.platforms;
      }
      // optionalAttrs ((args.src.meta.homepage or "") != "") {
        homepage = args.src.meta.homepage;
      }
      // meta;
    }

    // optionalAttrs (emacs.withNativeCompilation or false) {

      addEmacsNativeLoadPath = args.addEmacsNativeLoadPath or true;

      postInstall = ''
        # Besides adding the output directory to the native load path, make sure
        # the current package's elisp files are in the load path, otherwise
        # (require 'file-b) from file-a.el in the same package will fail.
        mkdir -p $out/share/emacs/native-lisp
        addEmacsVars "$out"

        # package-activate-all is used to activate packages.  In other builder
        # helpers, package-initialize is used for this purpose because
        # package-activate-all is not available before Emacs 27.
        find $out/share/emacs -type f -name '*.el' -not -name ".dir-locals.el" -print0 \
          | xargs --verbose -0 -I {} -n 1 -P $NIX_BUILD_CORES sh -c \
              "emacs \
                 --batch \
                 -f package-activate-all \
                 --eval '(setq native-comp-eln-load-path (cdr native-comp-eln-load-path))' \
                 --eval '(let ((default-directory \"$out/share/emacs/site-lisp\")) (normal-top-level-add-subdirs-to-load-path))' \
                 --eval '(setq large-file-warning-threshold nil)' \
                 --eval '(setq byte-compile-error-on-warn ${
                   if finalAttrs.turnCompilationWarningToError then "t" else "nil"
                 })' \
                 -f batch-native-compile {} \
               || exit ${if finalAttrs.ignoreCompilationError then "0" else "\\$?"}"
      ''
      + postInstall;
    }

```
