---
source: cairns/nix-lib-systems-inspect-patterns-ismusl.md
tags: [nix-ref-generated, nix-ref-libdata, ismusl]
type: reference
status: active
verified: 2026-12-08
---

> lib.systems.inspect.patterns.isMusl -- 5 systems

# lib.systems.inspect.patterns.isMusl

```json
[
  {
    "abi": {
      "name": "musl"
    }
  },
  {
    "abi": {
      "eabi": true,
      "float": "soft",
      "name": "musleabi"
    }
  },
  {
    "abi": {
      "eabi": true,
      "float": "hard",
      "name": "musleabihf"
    }
  },
  {
    "abi": {
      "abi": "n32",
      "name": "muslabin32"
    }
  },
  {
    "abi": {
      "abi": "64",
      "name": "muslabi64"
    }
  }
]
```

## Related cairns

- [[nix-reference]]
