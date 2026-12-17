+++
name = "python-structuredattrs-makewrapperargs"
description = "buildPythonPackage defaults __structuredAttrs to true in nixpkgs from mid-October 2026, so a makeWrapperArgs entry written as one string with spaces (\"--prefix PATH : ${...}\") dies with 'makeWrapper doesn't understand the arg'. The fix is separate list elements. nixpkgs' own doc comment still shows the broken pattern."
type = "reference"
tags = ["nix", "nixpkgs", "python", "buildPythonPackage", "structuredAttrs", "makeWrapperArgs", "bump", "fixupPhase"]
related = []
status = "migrated"
verified = 2026-10-21
+++

Measured 2026-10-21: `mk-python-derivation.nix` and `wrap.sh` were read at both nixpkgs revisions through `gh api`, and a package using the pattern was built alone against the new lock with the fix. The generated wrapper was read to confirm the intended bin dirs are on PATH.

## The failure

```
Builder called die: makeWrapper doesn't understand the arg --prefix PATH : /nix/store/...-coreutils-9.12/bin:/nix/store/...-psmisc-23.7/bin
```

in `fixupPhase` of a Python package. The failing pattern in the package definition was:

```nix
makeWrapperArgs = [ "--prefix PATH : ${pkgs.lib.makeBinPath [ ... ]}" ];
```

## Why it broke on the bump, not before (CONFIRMED from source at both revs)

The wrap hook (`pkgs/development/interpreters/python/wrap.sh`) is IDENTICAL at the old pin `fe13242281a6` and the new one `02c087f3fe67`. It handles both shapes: if `makeWrapperArgs` is a bash array it passes each element through as ONE argument; otherwise it word-splits the string. What changed is `mk-python-derivation.nix`: the new rev has `__structuredAttrs ? true` (line 209), the old rev has no such line. The global default `structuredAttrsByDefault` is still false at both revs. So the one-string form silently relied on word-splitting, and structured attrs turn it into a real array of one element with spaces in it.

Tell: every build log line says `structuredAttrs is enabled`.

## The fix

Write `makeWrapperArgs` as a list of separate elements: `"--prefix"`, then `"PATH"`, then `":"`, then the `pkgs.lib.makeBinPath` call over the wanted packages as its own element (not a string with the flag glued on).

This works whether the list reaches the hook as an array or as a split string.

## The trap that will bite again

nixpkgs' own comment in `mk-python-derivation.nix` (around line 275) still documents the broken one-string form: `makeWrapperArgs = [ "--prefix PATH : ''${lib.makeBinPath [ ... ] }" ]`. Copying that example reproduces this bug. Any `buildPythonPackage` or `buildPythonApplication` that passes flags to a wrapper needs the split form. To find affected packages in a configuration, search for `makeWrapperArgs`, `buildPythonPackage`, `buildPythonApplication` and `overridePythonAttrs`.

## Cheap way to test a change

Build only the affected attribute against the current lock instead of the whole system toplevel, because a failed full rebuild is slow.
