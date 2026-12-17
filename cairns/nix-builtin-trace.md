+++
name = "nix-builtin-trace"
description = "builtins.trace -- Evaluate *e1* and print its abstract syntax representation on standard error."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-trace", "lib-debug-trace", "lib-trace"]
related = ["nix-reference", "nix-lib-debug-trace"]
status = "active"
verified = "2026-12-08"
+++

# builtins.trace

`builtins.trace e1 e2` -- function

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

Evaluate *e1* and print its abstract syntax representation on
standard error. Then return *e2*. This function is useful for
debugging.

If the
[`debugger-on-trace`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-debugger-on-trace)
option is set to `true` and the `--debugger` flag is given, the
interactive debugger is started when `trace` is called (like
[`break`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-break)).

## doc (lix 2.95.4, lix 2.96.0)

Evaluate *e1* and print its abstract syntax representation on
standard error. Then return *e2*. This function is useful for
debugging.

If the
[`debugger-on-trace`](https://docs.lix.systems/manual/lix/stable/command-ref/conf-file.html#conf-debugger-on-trace)
option is set to `true` and the `--debugger` flag is given, the
interactive debugger will be started when `trace` is called (like
[`break`](https://docs.lix.systems/manual/lix/stable/language/builtins.html#builtins-break)).

## noogle

https://noogle.dev/f/builtins/trace/

aliases: `lib.debug.trace`, `lib.trace`
