+++
name = "nix-man-language-evaluation-stack-overflow"
description = "nix 2.35.6+jobserver (live) manual, language/evaluation.md: Stack overflow -- This error occurs when the call depth exceeds the maximum allowed limit."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/evaluation.md`
url: https://nix.dev/manual/nix/latest/language/evaluation.html

### Stack overflow

This error occurs when the call depth exceeds the maximum allowed limit.

```nix
let f = x: f (x + 1);
in f 0
=> error: stack overflow; max-call-depth exceeded
```

Stack overflow happens when too many function calls are nested without returning.
The maximum call depth is controlled by the [`max-call-depth` setting](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-max-call-depth).

[C API]: https://nix.dev/manual/nix/latest/c-api.html
