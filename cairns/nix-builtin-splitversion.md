+++
name = "nix-builtin-splitversion"
description = "builtins.splitVersion -- Split a string representing a version into its components, by the same version splitting logic underlying the version comparison in `nix-env -u`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-splitversion", "lib-splitversion", "lib-versions-splitversion"]
related = ["nix-reference", "nix-lib-versions-splitversion"]
status = "active"
verified = "2026-12-08"
+++

# builtins.splitVersion

`builtins.splitVersion s` -- function

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes |
| nix 2.36.0 | yes |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | yes |
| nixdram 2.36.0-4 | yes |
| nixsuper 2.35.0pre-b327961 | yes |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Split a string representing a version into its components, by the
same version splitting logic underlying the version comparison in
[`nix-env -u`](../command-ref/nix-env/upgrade.md).

## noogle

https://noogle.dev/f/builtins/splitVersion/

aliases: `lib.splitVersion`, `lib.versions.splitVersion`
