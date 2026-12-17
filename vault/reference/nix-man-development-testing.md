---
source: cairns/nix-man-development-testing.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-testing

> nix 2.35.6+jobserver (live) manual, development/testing.md: Coverage analysis -- A [coverage analysis report] is available online You can build it yourself: [coverage analysis report]: https://hydra.nixos.org/job/nix/master/coverage/lates...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/testing.md`
url: https://nix.dev/manual/nix/latest/development/testing.html

## Coverage analysis

A [coverage analysis report] is available online
You can build it yourself:

[coverage analysis report]: https://hydra.nixos.org/job/nix/master/coverage/latest/download-by-type/report/coverage

```
# nix build .#hydraJobs.coverage
# xdg-open ./result/index.html
```

[Extensive records of build metrics](https://hydra.nixos.org/job/nix/master/coverage#tabs-charts), such as test coverage over time, are also available online.

## Related cairns

- [[nix-reference]]
