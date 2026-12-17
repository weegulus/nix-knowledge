+++
name = "nix-builtin-currenttime"
description = "builtins.currentTime -- Return the Unix time at first evaluation."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-currenttime"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.currentTime

`builtins.currentTime` -- constant

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes, impure only (integer) |
| nix 2.36.0 | yes, impure only (integer) |
| determinate 3.24.5-main.59ec5e4 | yes, impure only (integer) |
| lix 2.95.4 | yes, impure only (integer) |
| lix 2.96.0 | yes, impure only (integer) |
| manix 2.37.0pre-5cc4538 | yes, impure only (integer) |
| nixdram 2.36.0-4 | yes, impure only (integer) |
| nixsuper 2.35.0pre-b327961 | yes, impure only (integer) |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Return the [Unix time](https://en.wikipedia.org/wiki/Unix_time) at first evaluation.
Repeated references to that name re-use the initially obtained value.

Example:

```console
$ nix repl
Welcome to Nix 2.15.1 Type :? for help.

nix-repl> builtins.currentTime
1683705525

nix-repl> builtins.currentTime
1683705525
```

The [store path](https://nix.dev/manual/nix/latest/store/store-path.html) of a derivation depending on `currentTime` differs for each evaluation, unless both evaluate `builtins.currentTime` in the same second.

## doc (lix 2.95.4, lix 2.96.0)

Return the [Unix time](https://en.wikipedia.org/wiki/Unix_time) at first evaluation.
Repeated references to that name will re-use the initially obtained value.

Example:

```console
$ nix repl
Welcome to Nix 2.15.1 Type :? for help.

nix-repl> builtins.currentTime
1683705525

nix-repl> builtins.currentTime
1683705525
```

The [store path](https://docs.lix.systems/manual/lix/stable/glossary.html#gloss-store-path) of a derivation depending on `currentTime` will differ for each evaluation, unless both evaluate `builtins.currentTime` in the same second.
