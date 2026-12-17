+++
name = "nix-lib-debug-throwtestfailures"
description = "lib.debug.throwTestFailures -- Pretty-print a list of test failures."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-debug-throwtestfailures"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.debug.throwTestFailures

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/debug.nix:619` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/debug/throwTestFailures/

Pretty-print a list of test failures.

This takes an attribute set containing `failures` (a list of test failures
produced by `runTests`) and pretty-prints each failing test, before
throwing an error containing the raw test data as JSON.

If the input list is empty, `null` is returned.

# Inputs

`failures`

: A list of test failures (produced `runTests`), each containing `name`,
  `expected`, and `result` attributes.

# Type

```
throwTestFailures :: {
  failures = [
    {
      name :: String;
      expected :: a;
      result :: a;
    }
  ];
}
->
Null
```

# Examples
:::{.example}

## `lib.debug.throwTestFailures` usage example

```nix
throwTestFailures {
  failures = [
    {
      name = "testDerivation";
      expected = derivation {
        name = "a";
        builder = "bash";
        system = "x86_64-linux";
      };
      result = derivation {
        name = "b";
        builder = "bash";
        system = "x86_64-linux";
      };
    }
  ];
}
->
trace: FAIL testDerivation:
  Expected: <derivation a>
    Result: <derivation b>

error:
       … while evaluating the file '...':

       … caused by explicit throw
         at /nix/store/.../lib/debug.nix:528:7:
          527|       in
          528|       throw (
             |       ^
          529|         builtins.seq traceFailures (

       error: 1 tests failed:
       - testDerivation

       [{"expected":"/nix/store/xh7kyqp69mxkwspmi81a94m9xx74r8dr-a","name":"testDerivation","result":"/nix/store/503l84nir4zw57d1shfhai25bxxn16c6-b"}]
null
```

:::
