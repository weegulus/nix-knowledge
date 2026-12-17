+++
name = "nix-builtin-import"
description = "builtins.import -- Load, parse, and return the Nix expression in the file *path*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-import"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.import

`builtins.import path` -- function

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

Load, parse, and return the Nix expression in the file *path*.

> **Note**
>
> Unlike some languages, `import` is a regular function in Nix.

The *path* argument must meet the same criteria as an [interpolated expression](https://nix.dev/manual/nix/latest/language/string-interpolation.html#interpolated-expression).

If *path* is a directory, the file `default.nix` in that directory is used if it exists.

> **Example**
>
> ```console
> $ echo 123 > default.nix
> ```
>
> Import `default.nix` from the current directory.
>
> ```nix
> import ./.
> ```
>
>     123

Evaluation aborts if the file doesn’t exist or contains an invalid Nix expression.

A Nix expression loaded by `import` must not contain any *free variables*, that is, identifiers that are not defined in the Nix expression itself and are not built-in.
Therefore, it cannot refer to variables that are in scope at the call site.

> **Example**
>
> If you have a calling expression
>
> ```nix
> rec {
>   x = 123;
>   y = import ./foo.nix;
> }
> ```
>
>  then the following `foo.nix` throws an error:
>
>  ```nix
>  # foo.nix
>  x + 456
>  ```
>
>  since `x` is not in scope in `foo.nix`.
> If you want `x` to be available in `foo.nix`, pass it as a function argument:
>
>  ```nix
>  rec {
>    x = 123;
>    y = import ./foo.nix x;
>  }
>  ```
>
>  and
>
>  ```nix
>  # foo.nix
>  x: x + 456
>  ```
>
>  The function argument doesn’t have to be called `x` in `foo.nix`; any name would work.

## doc (lix 2.95.4, lix 2.96.0)

Load, parse and return the Nix expression in the file *path*.

The value *path* can be a path, a string, or an attribute set with an
`__toString` attribute or a `outPath` attribute (as derivations or flake
inputs typically have).

If *path* is a directory, the file `default.nix` in that directory
is loaded.

Evaluation aborts if the file doesn’t exist or contains
an incorrect Nix expression. `import` implements Nix’s module
system: you can put any Nix expression (such as a set or a
function) in a separate file, and use it from Nix expressions in
other files.

> **Note**
>
> Unlike some languages, `import` is a regular function in Nix.
> Paths using the angle bracket syntax (e.g., `import` *\<foo\>*)
> are normal [path values](https://docs.lix.systems/manual/lix/stable/language/values.html#type-path).

A Nix expression loaded by `import` must not contain any *free
variables* (identifiers that are not defined in the Nix expression
itself and are not built-in). Therefore, it cannot refer to
variables that are in scope at the call site. For instance, if you
have a calling expression

```nix
rec {
  x = 123;
  y = import ./foo.nix;
}
```

then the following `foo.nix` will give an error:

```nix
x + 456
```

since `x` is not in scope in `foo.nix`. If you want `x` to be
available in `foo.nix`, you should pass it as a function argument:

```nix
rec {
  x = 123;
  y = import ./foo.nix x;
}
```

and

```nix
x: x + 456
```

(The function argument doesn’t have to be called `x` in `foo.nix`;
any name would work.)

## noogle

https://noogle.dev/f/builtins/import/
