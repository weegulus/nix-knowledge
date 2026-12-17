+++
name = "nix-builtin-storedir"
description = "builtins.storeDir -- Logical file system location of the Nix store currently in use."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-storedir"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.storeDir

`builtins.storeDir` -- constant

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes (string) |
| nix 2.36.0 | yes (string) |
| determinate 3.24.5-main.59ec5e4 | yes (string) |
| lix 2.95.4 | yes (string) |
| lix 2.96.0 | yes (string) |
| manix 2.37.0pre-5cc4538 | yes (string) |
| nixdram 2.36.0-4 | yes (string) |
| nixsuper 2.35.0pre-b327961 | yes (string) |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Logical file system location of the [Nix store](https://nix.dev/manual/nix/latest/glossary.html#gloss-store) currently in use.

This value is determined by the `store` parameter in [Store URLs](https://nix.dev/manual/nix/latest/store/types/index.html#store-url-format):

```shell-session
$ nix-instantiate --store 'dummy://?store=/blah' --eval --expr builtins.storeDir
"/blah"
```
