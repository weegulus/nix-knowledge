+++
name = "nix-builtin-parsedrvname"
description = "builtins.parseDrvName -- Split the string *s* into a package name and version."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-parsedrvname", "lib-parsedrvname", "lib-strings-parsedrvname"]
related = ["nix-reference", "nix-lib-strings-parsedrvname"]
status = "active"
verified = "2026-12-08"
+++

# builtins.parseDrvName

`builtins.parseDrvName s` -- function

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

Split the string *s* into a package name and version. The package
name is everything up to but not including the first dash not followed
by a letter, and the version is everything following that dash. The
result is returned in a set `{ name, version }`. Thus,
`builtins.parseDrvName "nix-0.12pre12876"` returns `{ name =
"nix"; version = "0.12pre12876"; }`.

## noogle

https://noogle.dev/f/builtins/parseDrvName/

aliases: `lib.parseDrvName`, `lib.strings.parseDrvName`
