---
source: cairns/lix-man-known-issues-non-isolated-build-limits.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-known-issues-non-isolated-build-limits

> lix 2.96.0 manual, known-issues/non-isolated-build-limits.md: What are non-isolated builds? -- In Lix, only builds done on Linux with `sandbox = true` and a functioning `pasta-path` are isolated from the rest of the system, all other builds are conside...

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/known-issues/non-isolated-build-limits.md`

## What are non-isolated builds?

In Lix, only builds done on Linux with `sandbox = true` and a functioning
`pasta-path` are isolated from the rest of the system, all other builds are
considered non-isolated to some degree.

For example, running Lix with [Pasta](https://docs.lix.systems/manual/lix/stable/advanced-topics/pasta.html)
disabled makes the host network visible to fixed-output derivations, reducing
isolation somewhat.

## Related cairns

- [[nix-reference]]
