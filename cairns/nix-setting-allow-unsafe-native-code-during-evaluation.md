+++
name = "nix-setting-allow-unsafe-native-code-during-evaluation"
description = "nix.conf setting allow-unsafe-native-code-during-evaluation -- Enable built-in functions that allow executing native code."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-allow-unsafe-native-code-during-evaluation"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: allow-unsafe-native-code-during-evaluation

`allow-unsafe-native-code-during-evaluation = ...` in nix.conf, `--allow-unsafe-native-code-during-evaluation` / `--option allow-unsafe-native-code-during-evaluation ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `false` |  |
| nix 2.36.0 | yes | `false` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `false` |  |
| lix 2.95.4 | yes | `false` |  |
| lix 2.96.0 | yes | `false` |  |
| manix 2.37.0pre-5cc4538 | yes | `false` |  |
| nixdram 2.36.0-4 | yes | `false` |  |
| nixsuper 2.35.0pre-b327961 | yes | `false` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Enable built-in functions that allow executing native code.

In particular, this adds:
- `builtins.importNative` *path* *symbol*

  Opens dynamic shared object (DSO) at *path*, loads the function with the symbol name *symbol* from it and runs it.
  The loaded function must have the following signature:
  ```cpp
  extern "C" typedef void (*ValueInitialiser) (EvalState & state, Value & v);
  ```

  The [Nix C++ API documentation](https://nix.dev/manual/nix/latest/development/documentation.html#api-documentation) has more details on evaluator internals.

- `builtins.exec` *arguments*

  Execute a program, where *arguments* are specified as a list of strings, and parse its output as a Nix expression.

## doc (lix 2.95.4, lix 2.96.0)

Enable built-in functions that allow executing native code.

In particular, this adds:
- `builtins.importNative` *path* *symbol*

  Runs function with *symbol* from a dynamic shared object (DSO) at *path*.
  This may be used to add new builtins to the Nix language.
  The procedure must have the following signature:
  ```cpp
  extern "C" typedef void (*ValueInitialiser) (EvalState & state, Value & v);
  ```

- `builtins.exec` *arguments*

  Execute a program, where *arguments* are specified as a list of strings, and parse its output as a Nix expression.
