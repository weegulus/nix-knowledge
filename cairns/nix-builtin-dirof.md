+++
name = "nix-builtin-dirof"
description = "builtins.dirOf -- Return the directory part of the string *s*, that is, everything before the final slash in the string."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-dirof", "lib-dirof", "lib-filesystem-dirof"]
related = ["nix-reference", "nix-lib-filesystem-dirof"]
status = "active"
verified = "2026-12-08"
+++

# builtins.dirOf

`builtins.dirOf s` -- function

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

Return the directory part of the string *s*, that is, everything
before the final slash in the string. This is similar to the GNU
`dirname` command.

## noogle

https://noogle.dev/f/builtins/dirOf/

aliases: `lib.dirOf`, `lib.filesystem.dirOf`
