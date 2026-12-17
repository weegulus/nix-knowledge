+++
name = "nix-lib-trivial-warn"
description = "lib.trivial.warn -- `warn` *`message`* *`value`* Print a warning before returning the second argument."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-warn", "builtins-warn", "lib-warn"]
related = ["nix-reference", "nix-builtin-warn"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.warn

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:867` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `builtins.warn`, `lib.warn`

noogle: https://noogle.dev/f/lib/trivial/warn/

`warn` *`message`* *`value`*

Print a warning before returning the second argument.

See [`builtins.warn`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-warn) (Nix >= 2.23).
On older versions, the Nix 2.23 behavior is emulated with [`builtins.trace`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-warn), including the [`NIX_ABORT_ON_WARN`](https://nix.dev/manual/nix/latest/command-ref/conf-file#conf-abort-on-warn) behavior, but not the `nix.conf` setting or command line option.

# Inputs

*`message`* (String)

: Warning message to print before evaluating *`value`*.

*`value`* (any value)

: Value to return as-is.

# Type

```
warn :: String -> a -> a
```
