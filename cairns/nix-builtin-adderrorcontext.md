+++
name = "nix-builtin-adderrorcontext"
description = "builtins.addErrorContext -- Evaluate *context*, which can be coerced to a string, and append it to any error or stack traces displayed while evaluating *value*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-adderrorcontext", "lib-adderrorcontext", "lib-debug-adderrorcontext"]
related = ["nix-reference", "nix-lib-debug-adderrorcontext"]
status = "active"
verified = "2026-12-08"
+++

# builtins.addErrorContext

`builtins.addErrorContext context value` -- function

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
| nixsuper 2.35.0pre-b327961 | yes, undocumented (in `builtins`, not in the doc dump) |

## doc (nix 2.35.6+jobserver (live), determinate 3.24.5-main.59ec5e4)

Evaluate *context*, which can be coerced to a string,
and append it to any error or stack traces displayed while evaluating *value*.
Then return *value*.

This function is useful for providing helpful context in complex Nix expressions
when the evaluation of *value* fails.
The additional context is applied when evaluating *value* itself fails,
not when attributes or elements of *value* are evaluated.

For example, the module system from nixpkgs uses this to show
the relevant information about the options that were evaluating
when an error occurs.

```nix-repl
nix-repl> addErrorContext "while evaluating foo" (throw "bar")
error:
       … while evaluating foo

       … while calling the 'throw' builtin
         at «string»:1:56:
            1| with builtins; addErrorContext "while evaluating foo" (throw "bar")
             |                                                        ^

       error: bar
```

## doc (nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4)

Evaluate *context*, which can be coerced to a string,
and append it to any error or stack traces displayed while evaluating *value*.
Then return *value*.

This function is useful for providing helpful context in complex Nix expressions
when the evaluation of *value* fails.
The additional context is applied when evaluating *value* itself fails,
not when attributes or elements of *value* are evaluated.

If evaluating *context* fails as well, the error from *value* propagates to the caller unchanged.

For example, the module system from nixpkgs uses this to show
the relevant information about the options that were evaluating
when an error occurs.

```nix-repl
nix-repl> addErrorContext "while evaluating foo" (throw "bar")
error:
       … while evaluating foo

       … while calling the 'throw' builtin
         at «string»:1:56:
            1| with builtins; addErrorContext "while evaluating foo" (throw "bar")
             |                                                        ^

       error: bar
```

## doc (lix 2.95.4)

This adds a `message` to be shown in the stacktrace in the event of
a failure during the evaluation of `expr`.

For example, if a file `err.nix` contains the following:

```nix
let
  countDown =
    n:
    if n == 0 then
      throw "kaboom"
    else
      builtins.addErrorContext "while counting down; n = ${toString n}" ("x" + countDown (n - 1));
in
countDown 2
```

Then, evaluating the file will give the following stack trace:

```console
$ nix-instantiate --show-trace err.nix
error:
       … from call site
         at /home/plop/git.lix.systems/lix-project/lix/err.nix:9:1:
            8| in
            9| countDown 2
             | ^
           10|

       … while calling 'countDown'
         at /home/plop/git.lix.systems/lix-project/lix/err.nix:3:5:
            2|   countDown =
            3|     n:
             |     ^
            4|     if n == 0 then

       … while calling the 'addErrorContext' builtin
         at /home/plop/git.lix.systems/lix-project/lix/err.nix:7:7:
            6|     else
            7|       builtins.addErrorContext "while counting down; n = ${toString n}" ("x" + countDown (n - 1));
             |       ^
            8| in

       … while counting down; n = 2

       … from call site
         at /home/plop/git.lix.systems/lix-project/lix/err.nix:7:80:
            6|     else
            7|       builtins.addErrorContext "while counting down; n = ${toString n}" ("x" + countDown (n - 1));
             |                                                                                ^
            8| in

       … while calling 'countDown'
         at /home/plop/git.lix.systems/lix-project/lix/err.nix:3:5:
            2|   countDown =
            3|     n:
             |     ^
            4|     if n == 0 then

       … while calling the 'addErrorContext' builtin
         at /home/plop/git.lix.systems/lix-project/lix/err.nix:7:7:
            6|     else
            7|       builtins.addErrorContext "while counting down; n = ${toString n}" ("x" + countDown (n - 1));
             |       ^
            8| in

       … while counting down; n = 1

       … from call site
         at /home/plop/git.lix.systems/lix-project/lix/err.nix:7:80:
            6|     else
            7|       builtins.addErrorContext "while counting down; n = ${toString n}" ("x" + countDown (n - 1));
             |                                                                                ^
            8| in

       … while calling 'countDown'
         at /home/plop/git.lix.systems/lix-project/lix/err.nix:3:5:
            2|   countDown =
            3|     n:
             |     ^
            4|     if n == 0 then

       … caused by explicit throw
         at /home/plop/git.lix.systems/lix-project/lix/err.nix:5:7:
            4|     if n == 0 then
            5|       throw "kaboom"
             |       ^
            6|     else

       error: kaboom
```

## doc (lix 2.96.0)

This adds a `message` to be shown in the stacktrace in the event of
a failure during the evaluation of `expr`.

For example, if a file `err.nix` contains the following:

```nix
let
  countDown =
    n:
    if n == 0 then
      throw "kaboom"
    else
      builtins.addErrorContext "while counting down; n = ${toString n}" ("x" + countDown (n - 1));
in
countDown 2
```

Then, evaluating the file will give the following stack trace:

```console
$ nix-instantiate err.nix
error:
       … while counting down; n = 2

       … while counting down; n = 1

       … caused by explicit throw
         at err.nix:5:7:
            4|     if n == 0 then
            5|       throw "kaboom"
             |       ^
            6|     else

       error: kaboom
```

## noogle

https://noogle.dev/f/builtins/addErrorContext/

aliases: `lib.addErrorContext`, `lib.debug.addErrorContext`
