+++
name = "nix-builtin-currentsystem"
description = "builtins.currentSystem -- The value of the `eval-system` or else `system` configuration option."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-currentsystem"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.currentSystem

`builtins.currentSystem` -- constant

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes, impure only (string) |
| nix 2.36.0 | yes, impure only (string) |
| determinate 3.24.5-main.59ec5e4 | yes, impure only (string) |
| lix 2.95.4 | yes, impure only (string) |
| lix 2.96.0 | yes, impure only (string) |
| manix 2.37.0pre-5cc4538 | yes, impure only (string) |
| nixdram 2.36.0-4 | yes, impure only (string) |
| nixsuper 2.35.0pre-b327961 | yes, impure only (string) |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

The value of the
[`eval-system`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-eval-system)
or else
[`system`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-system)
configuration option.

It can be used to set the `system` attribute for [`builtins.derivation`](https://nix.dev/manual/nix/latest/language/derivations.html) such that the resulting derivation can be built on the same system that evaluates the Nix expression:

```nix
 builtins.derivation {
   # ...
   system = builtins.currentSystem;
}
```

It can be overridden in order to create derivations for different system than the current one:

```console
$ nix-instantiate --system "mips64-linux" --eval --expr 'builtins.currentSystem'
"mips64-linux"
```
