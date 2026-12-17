+++
name = "nix-builtin-basenameof"
description = "builtins.baseNameOf -- Return the *base name* of either a path value *x* or a string *x*, depending on which type is passed, and according to the following rules."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-basenameof", "lib-basenameof", "lib-filesystem-basenameof"]
related = ["nix-reference", "nix-lib-filesystem-basenameof"]
status = "active"
verified = "2026-12-08"
+++

# builtins.baseNameOf

`builtins.baseNameOf x` -- function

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

Return the *base name* of either a [path value](https://nix.dev/manual/nix/latest/language/types.html#type-path) *x* or a string *x*, depending on which type is passed, and according to the following rules.

For a path value, the *base name* is considered to be the part of the path after the last directory separator, including any file extensions.
This is the simple case, as path values don't have trailing slashes.

When the argument is a string, a more involved logic applies. If the string ends with a `/`, only this one final slash is removed.

After this, the *base name* is returned as previously described, assuming `/` as the directory separator. (Note that evaluation must be platform independent.)

This is somewhat similar to the [GNU `basename`](https://www.gnu.org/software/coreutils/manual/html_node/basename-invocation.html) command, but GNU `basename` strips any number of trailing slashes.

## doc (lix 2.95.4, lix 2.96.0)

Return the *base name* of the string *s*, that is, everything
following the final slash in the string. This is similar to the GNU
`basename` command.

## noogle

https://noogle.dev/f/builtins/baseNameOf/

aliases: `lib.baseNameOf`, `lib.filesystem.baseNameOf`
