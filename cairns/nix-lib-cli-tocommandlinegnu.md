+++
name = "nix-lib-cli-tocommandlinegnu"
description = "lib.cli.toCommandLineGNU -- Converts an attribute set into a list of GNU-style command-line arguments."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-cli-tocommandlinegnu"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.cli.toCommandLineGNU

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/cli.nix:241` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/cli/toCommandLineGNU/

Converts an attribute set into a list of GNU-style command-line arguments.

`toCommandLineGNU` returns a list of string arguments.

# Inputs

`options`

: Options, see below.

`attrs`

: The attributes to transform into arguments.

## Options

`isLong`

: A function that determines whether an option is long or short.

`explicitBool`

: Whether or not boolean option arguments should be formatted explicitly.

`formatArg`

: A function that turns the option argument into a string.

# Examples

:::{.example}
## `lib.cli.toCommandLineGNU` usage example

```nix
lib.cli.toCommandLineGNU {} {
  v = true;
  verbose = [true true false null];
  i = ".bak";
  testsuite = ["unit" "integration"];
  e = ["s/a/b/" "s/b/c/"];
  n = false;
  data = builtins.toJSON {id = 0;};
}
=> [
  "--data={\"id\":0}"
  "-es/a/b/"
  "-es/b/c/"
  "-i.bak"
  "--testsuite=unit"
  "--testsuite=integration"
  "-v"
  "--verbose"
  "--verbose"
]
```

:::
