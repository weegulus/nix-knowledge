+++
name = "nix-builtin-warn"
description = "builtins.warn -- Evaluate *e1*, which must be a string, and print it on standard error as a warning."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-warn", "lib-trivial-warn", "lib-warn"]
related = ["nix-reference", "nix-lib-trivial-warn"]
status = "active"
verified = "2026-12-08"
+++

# builtins.warn

`builtins.warn e1 e2` -- function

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Evaluate *e1*, which must be a string, and print it on standard error as a warning.
Then return *e2*.
This function is useful for non-critical situations where attention is advisable.

If the
[`debugger-on-trace`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-debugger-on-trace)
or [`debugger-on-warn`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-debugger-on-warn)
option is set to `true` and the `--debugger` flag is given, the
interactive debugger will be started when `warn` is called (like
[`break`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-break)).

If the
[`abort-on-warn`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-abort-on-warn)
option is set, the evaluation is aborted after the warning is printed.
This is useful to reveal the stack trace of the warning, when the context is non-interactive and a debugger can not be launched.

## doc (determinate 3.24.5-main.59ec5e4)

Evaluate *e1*, which must be a string, and print it on standard error as a warning.
Then return *e2*.
This function is useful for non-critical situations where attention is advisable.

If the
[`debugger-on-trace`](@docroot@/command-ref/conf-file.md#conf-debugger-on-trace)
or [`debugger-on-warn`](@docroot@/command-ref/conf-file.md#conf-debugger-on-warn)
option is set to `true` and the `--debugger` flag is given, the
interactive debugger is started when `warn` is called (like
[`break`](@docroot@/language/builtins.md#builtins-break)).

If the
[`abort-on-warn`](@docroot@/command-ref/conf-file.md#conf-abort-on-warn)
option is set, the evaluation is aborted after the warning is printed.
This is useful to reveal the stack trace of the warning, when the context is non-interactive and a debugger can not be launched.

## doc (lix 2.95.4, lix 2.96.0)

Evaluate string *msg* and print it on standard error. Then return *e2*.
This function is useful for warning about unexpected conditions without aborting evaluation.
If the [`debugger-on-warn`](https://docs.lix.systems/manual/lix/stable/command-ref/conf-file.html#conf-debugger-on-trace) option is set to `true` and the `--debugger` flag is given, the interactive debugger will be started when `warn` is called (like [`break`](https://docs.lix.systems/manual/lix/stable/language/builtins.html#builtins-break)).

## noogle

https://noogle.dev/f/builtins/warn/

aliases: `lib.trivial.warn`, `lib.warn`
