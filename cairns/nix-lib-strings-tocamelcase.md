+++
name = "nix-lib-strings-tocamelcase"
description = "lib.strings.toCamelCase -- Converts a string to camelCase."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-tocamelcase", "lib-tocamelcase"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.toCamelCase

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1679` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.toCamelCase`

noogle: https://noogle.dev/f/lib/strings/toCamelCase/

Converts a string to camelCase. Handles snake_case, PascalCase,
kebab-case strings as well as strings delimited by spaces.

# Inputs

`string`
: The string to convert to camelCase

# Type

```
toCamelCase :: String -> String
```

# Examples
:::{.example}
## `lib.strings.toCamelCase` usage example

```nix
toCamelCase "hello-world"
=> "helloWorld"
toCamelCase "hello_world"
=> "helloWorld"
toCamelCase "hello world"
=> "helloWorld"
toCamelCase "HelloWorld"
=> "helloWorld"
```

:::
