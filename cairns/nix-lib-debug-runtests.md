+++
name = "nix-lib-debug-runtests"
description = "lib.debug.runTests -- Evaluates a set of tests."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-debug-runtests", "lib-runtests"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.debug.runTests

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/debug.nix:512` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.runTests`

noogle: https://noogle.dev/f/lib/debug/runTests/

Evaluates a set of tests.

A test is an attribute set `{expr, expected}`,
denoting an expression and its expected result.

The result is a `list` of __failed tests__, each represented as
`{name, expected, result}`,

- expected
  - What was passed as `expected`
- result
  - The actual `result` of the test

Used for regression testing of the functions in lib; see
tests.nix for more examples.

Important: Only attributes that start with `test` are executed.

- If you want to run only a subset of the tests add the attribute `tests = ["testName"];`

# Inputs

`tests`

: Tests to run

# Type

```
runTests :: {
  tests :: [String];
  ${testName} :: {
    expr :: a;
    expected :: a;
  };
}
->
[
  {
    name :: String;
    expected :: a;
    result :: a;
  }
]
```

# Examples
:::{.example}
## `lib.debug.runTests` usage example

```nix
runTests {
  testAndOk = {
    expr = lib.and true false;
    expected = false;
  };
  testAndFail = {
    expr = lib.and true false;
    expected = true;
  };
}
->
[
  {
    name = "testAndFail";
    expected = true;
    result = false;
  }
]
```

:::
