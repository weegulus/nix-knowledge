+++
name = "nix-builtin-scopedimport"
description = "builtins.scopedImport -- Load, parse, and return the Nix expression in the file *path*, with the attributes from *scope* available as variables in the lexical scope of the imported file."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-scopedimport"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.scopedImport

`builtins.scopedImport scope path` -- function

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

Load, parse, and return the Nix expression in the file *path*, with the attributes from *scope* available as variables in the lexical scope of the imported file.

This function is similar to [`import`](#builtins-import), but allows you to provide additional variables that will be available in the scope of the imported expression.
The *scope* argument must be an attribute set; each attribute becomes a variable available in the imported file.
Built-in functions and values remain accessible unless shadowed by *scope* attributes.

> **Note**
>
> Variables from *scope* shadow built-ins with the same name, allowing you to override built-ins for the imported expression.

> **Note**
>
> Unlike [`import`](#builtins-import), `scopedImport` does not memoize evaluation results.
> While the parsing result may be reused, each call produces a distinct value.
> This is observable through performance and side effects such as [`builtins.trace`](#builtins-trace).

The *path* argument must meet the same criteria as an [interpolated expression](https://nix.dev/manual/nix/latest/language/string-interpolation.html#interpolated-expression).

If *path* is a directory, the file `default.nix` in that directory is used if it exists.

> **Example**
>
> Create a file `greet.nix`:
>
> ```nix
> # greet.nix
> "${greeting}, ${name}!"
> ```
>
> Import it with additional variables in scope:
>
> ```nix
> scopedImport { greeting = "Hello"; name = "World"; } ./greet.nix
> ```
>
>     "Hello, World!"

Evaluation aborts if the file doesn't exist or contains an invalid Nix expression.

## doc (lix 2.95.4, lix 2.96.0)

> **Warning**
>
> This builtin's use is heavily discouraged, it has many drawbacks and may be removed
> in a future version of Lix.

Functions like [`import`](#builtins-import) with the exception that
it takes a `scope`, which is a set of attributes to be added to the
lexical scope of the expression.

This essentially allows overriding the ambient builtin variables.

For example, if `foo.nix` is a file containing the following content:

```nix
x
```

then the following expression

```nix
scopedImport { x = 1; } ./foo.nix
```

will evaluate to `1`.

Another application is overriding builtin functions or constants, e.g. to
trace all calls to `map`, one can do:

```nix
let
  overrides = {
    map = f: xs: builtins.trace "map called!" (map f xs);

    # Ensure that our override gets propagated by calls to
    # import/scopedImport.
    import = fn: scopedImport overrides fn;

    scopedImport = attrs: fn: scopedImport (overrides // attrs) fn;

    # Also update ‘builtins’.
    builtins = builtins // overrides;
  };
in scopedImport overrides ./bla.nix
```

Similarly, it can be used to extend the set of builtin functions.

> **Warning**
>
> One of the downsides of `scopedImport` is that it bypasses the evaluation cache.
> This means that importing a file multiple times will lead to multiple expensive
> parsings and evaluations.

## noogle

https://noogle.dev/f/builtins/scopedImport/
