---
source: cairns/nix-lib-trivial-importjson.md
tags: [nix-ref-generated, nix-ref-lib, lib-trivial-importjson, lib-importjson]
type: reference
status: active
verified: 2026-12-08
---

> lib.trivial.importJSON -- Reads a JSON file.

# lib.trivial.importJSON

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:794` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.importJSON`

noogle: https://noogle.dev/f/lib/trivial/importJSON/

Reads a JSON file.

# Examples
:::{.example}
## `lib.trivial.importJSON` usage example

example.json
```json
{
  "title": "Example JSON",
  "hello": {
    "world": "foo",
    "bar": {
      "foobar": true
    }
  }
}
```

```nix
importJSON ./example.json
=> {
  title = "Example JSON";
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
importJSON :: Path -> Any
```

## Related cairns

- [[nix-reference]]
