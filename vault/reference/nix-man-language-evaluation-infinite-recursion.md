---
source: cairns/nix-man-language-evaluation-infinite-recursion.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-evaluation-infinite-recursion

> nix 2.35.6+jobserver (live) manual, language/evaluation.md: Infinite recursion -- This error occurs when a value depends on itself through a cycle, making it impossible to compute.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/evaluation.md`
url: https://nix.dev/manual/nix/latest/language/evaluation.html

### Infinite recursion

This error occurs when a value depends on itself through a cycle, making it impossible to compute.

```nix
let x = x; in x
=> error: infinite recursion encountered
```

Infinite recursion happens at the value level when evaluating an expression requires evaluating the same expression again.

Despite the name, infinite recursion is cheap to compute and does not involve a stack overflow.
The cycle is finite and fairly easy to detect.

## Related cairns

- [[nix-reference]]
