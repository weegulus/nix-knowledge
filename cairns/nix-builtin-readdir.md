+++
name = "nix-builtin-readdir"
description = "builtins.readDir -- Return the contents of the directory *path* as a set mapping directory entries to the corresponding file type."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-readdir", "lib-filesystem-readdir", "lib-readdir"]
related = ["nix-reference", "nix-lib-filesystem-readdir"]
status = "active"
verified = "2026-12-08"
+++

# builtins.readDir

`builtins.readDir path` -- function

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

Return the contents of the directory *path* as a set mapping
directory entries to the corresponding file type. For instance, if
directory `A` contains a regular file `B` and another directory
`C`, then `builtins.readDir ./A` returns the set

```nix
{ B = "regular"; C = "directory"; }
```

The possible values for the file type are `"regular"`,
`"directory"`, `"symlink"` and `"unknown"`.

## doc (lix 2.95.4, lix 2.96.0)

Return the contents of the directory *path* as a set mapping
directory entries to the corresponding file type. For instance, if
directory `A` contains a regular file `B` and another directory
`C`, then `builtins.readDir ./A` will return the set

```nix
{ B = "regular"; C = "directory"; }
```

The possible values for the file type are `"regular"`,
`"directory"`, `"symlink"` and `"unknown"`.

## noogle

https://noogle.dev/f/builtins/readDir/

aliases: `lib.filesystem.readDir`, `lib.readDir`
