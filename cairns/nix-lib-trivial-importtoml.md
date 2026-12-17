+++
name = "nix-lib-trivial-importtoml"
description = "lib.trivial.importTOML -- Reads a TOML file."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-importtoml", "lib-importtoml"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.importTOML

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:841` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.importTOML`

noogle: https://noogle.dev/f/lib/trivial/importTOML/

Reads a TOML file.

# Examples
:::{.example}
## `lib.trivial.importTOML` usage example

example.toml
```toml
title = "TOML Example"

[hello]
world = "foo"

[hello.bar]
foobar = true
```

```nix
importTOML ./example.toml
=> {
  title = "TOML Example";
  hello = {
    world = "foo";
    bar = {
      foobar = true;
    };
  };
}
```

:::

# Inputs

`path`

: 1\. Function argument

# Type

```
importTOML :: Path -> Any
```
