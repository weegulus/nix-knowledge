---
source: cairns/nix-man-protocols-nix-archive-index-kaitai-struct-specification.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-protocols-nix-archive-index-kaitai-struct-specification

> nix 2.35.6+jobserver (live) manual, protocols/nix-archive/index.md: Kaitai Struct Specification -- The Nix Archive (NAR) format is also formally described using Kaitai Struct, an Interface Description Language (IDL) for defining binary data structures.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/protocols/nix-archive/index.md`
url: https://nix.dev/manual/nix/latest/protocols/nix-archive/index.html

## Kaitai Struct Specification

The Nix Archive (NAR) format is also formally described using [Kaitai Struct](https://kaitai.io/), an Interface Description Language (IDL) for defining binary data structures.

> Kaitai Struct provides a language-agnostic, machine-readable specification that can be compiled into parsers for various programming languages (e.g., C++, Python, Java, Rust).

```yaml
{{#include nar.ksy}}
```

The source of the spec can be found [here](https://github.com/nixos/nix/blob/master/src/nix-manual/source/protocols/nix-archive/nar.ksy). Contributions and improvements to the spec are welcomed.

## Related cairns

- [[nix-reference]]
