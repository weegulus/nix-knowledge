+++
name = "nix-builtin-readfiletype"
description = "builtins.readFileType -- Determine the directory entry type of a filesystem node, being one of `\"directory\"`, `\"regular\"`, `\"symlink\"`, or `\"unknown\"`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-readfiletype", "lib-filesystem-pathtype", "lib-filesystem-readfiletype", "lib-pathtype", "lib-readfiletype"]
related = ["nix-reference", "nix-lib-filesystem-pathtype"]
status = "active"
verified = "2026-12-08"
+++

# builtins.readFileType

`builtins.readFileType p` -- function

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Determine the directory entry type of a filesystem node, being
one of `"directory"`, `"regular"`, `"symlink"`, or `"unknown"`.

## doc (lix 2.95.4, lix 2.96.0)

Determine the directory entry type of a filesystem node, being
one of "directory", "regular", "symlink", or "unknown".

## noogle

https://noogle.dev/f/builtins/readFileType/

aliases: `lib.filesystem.pathType`, `lib.filesystem.readFileType`, `lib.pathType`, `lib.readFileType`
