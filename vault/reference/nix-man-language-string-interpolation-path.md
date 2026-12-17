---
source: cairns/nix-man-language-string-interpolation-path.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-string-interpolation-path

> nix 2.35.6+jobserver (live) manual, language/string-interpolation.md: Path -- Rather than writing

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/string-interpolation.md`
url: https://nix.dev/manual/nix/latest/language/string-interpolation.html

### Path

Rather than writing

```nix
./. + "/" + foo + "-" + bar + ".nix"
```

or

```nix
./. + "/${foo}-${bar}.nix"
```

you can instead write

```nix
./${foo}-${bar}.nix
```

## Related cairns

- [[nix-reference]]
