+++
name = "nix-builtin-nixpath"
description = "builtins.nixPath -- A list of search path entries used to resolve lookup paths."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-nixpath"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.nixPath

`builtins.nixPath` -- constant

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes (list) |
| nix 2.36.0 | yes (list) |
| determinate 3.24.5-main.59ec5e4 | yes (list) |
| lix 2.95.4 | yes (list) |
| lix 2.96.0 | yes (list) |
| manix 2.37.0pre-5cc4538 | yes (list) |
| nixdram 2.36.0-4 | yes (list) |
| nixsuper 2.35.0pre-b327961 | yes (list) |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

A list of search path entries used to resolve [lookup paths](https://nix.dev/manual/nix/latest/language/constructs/lookup-path.html).
Its value is primarily determined by the [`nix-path` configuration setting](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-nix-path), which are
- Overridden by the [`NIX_PATH`](https://nix.dev/manual/nix/latest/command-ref/env-common.html#env-NIX_PATH) environment variable or the `--nix-path` option
- Extended by the [`-I` option](https://nix.dev/manual/nix/latest/command-ref/opt-common.html#opt-I) or `--extra-nix-path`

> **Example**
>
> ```bash
> $ NIX_PATH= nix-instantiate --eval --expr "builtins.nixPath" -I foo=bar --no-pure-eval
> [ { path = "bar"; prefix = "foo"; } ]
> ```

Lookup path expressions are [desugared](https://en.wikipedia.org/wiki/Syntactic_sugar) using this and
[`builtins.findFile`](./builtins.html#builtins-findFile):

```nix
<nixpkgs>
```

is equivalent to:

```nix
builtins.findFile builtins.nixPath "nixpkgs"
```

## doc (lix 2.95.4, lix 2.96.0)

The search path used to resolve angle bracket path lookups.

Angle bracket expressions can be
[desugared](https://en.wikipedia.org/wiki/Syntactic_sugar)
using this and
[`builtins.findFile`](./builtins.html#builtins-findFile):

```nix
<nixpkgs>
```

is equivalent to:

```nix
builtins.findFile builtins.nixPath "nixpkgs"
```
