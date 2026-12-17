+++
name = "nix-lib-trivial-pipe"
description = "lib.trivial.pipe -- Pipes a value through a list of functions, left to right."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-pipe", "lib-pipe"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.pipe

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:152` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.pipe`

noogle: https://noogle.dev/f/lib/trivial/pipe/

Pipes a value through a list of functions, left to right.

# Inputs

`value`

: Value to start piping.

`fns`

: List of functions to apply sequentially.

# Type

```
pipe :: a -> [(a -> b) (b -> c) ... (x -> y) (y -> z)] -> z
```

# Examples
:::{.example}
## `lib.trivial.pipe` usage example

```nix
pipe 2 [
    (x: x + 2)  # 2 + 2 = 4
    (x: x * 2)  # 4 * 2 = 8
  ]
=> 8

# ideal to do text transformations
pipe [ "a/b" "a/c" ] [

  # create the cp command
  (map (file: ''cp "${src}/${file}" $out\n''))

  # concatenate all commands into one string
  lib.concatStrings

  # make that string into a nix derivation
  (pkgs.runCommand "copy-to-out" {})

]
=> <drv which copies all files to $out>

The output type of each function has to be the input type
of the next function, and the last function returns the
final value.
```

:::
