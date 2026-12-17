+++
name = "nix-builtin-compareversions"
description = "builtins.compareVersions -- Compare two strings representing versions and return `-1` if version *s1* is older than version *s2*, `0` if they are the same, and `1` if *s1* is newer than *s2*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-compareversions", "lib-compareversions", "lib-strings-compareversions", "lib-versions-compareversions"]
related = ["nix-reference", "nix-lib-versions-compareversions"]
status = "active"
verified = "2026-12-08"
+++

# builtins.compareVersions

`builtins.compareVersions s1 s2` -- function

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

Compare two strings representing versions and return `-1` if
version *s1* is older than version *s2*, `0` if they are the same,
and `1` if *s1* is newer than *s2*. The version comparison
algorithm is the same as the one used by [`nix-env
-u`](../command-ref/nix-env/upgrade.md).

## noogle

https://noogle.dev/f/builtins/compareVersions/

aliases: `lib.compareVersions`, `lib.strings.compareVersions`, `lib.versions.compareVersions`
