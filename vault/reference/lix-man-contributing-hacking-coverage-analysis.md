---
source: cairns/lix-man-contributing-hacking-coverage-analysis.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-contributing-hacking-coverage-analysis

> lix 2.96.0 manual, contributing/hacking.md: Coverage analysis -- A coverage analysis report will be available online in the future (FIXME(lix-hydra)).

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/contributing/hacking.md`

## Coverage analysis

A coverage analysis report will be available online in the future (FIXME(lix-hydra)).
You can build it yourself:

```
# nix build .#hydraJobs.coverage
# xdg-open ./result/coverage/index.html
```

Metrics about the change in line/function coverage over time will be available in the future (FIXME(lix-hydra)).

## Related cairns

- [[nix-reference]]
