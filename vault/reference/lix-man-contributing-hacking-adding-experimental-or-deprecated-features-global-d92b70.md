---
source: cairns/lix-man-contributing-hacking-adding-experimental-or-deprecated-features-global-d92b70.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-contributing-hacking-adding-experimental-or-deprecated-features-global-d92b70

> lix 2.96.0 manual, contributing/hacking.md: Adding experimental or deprecated features, global settings, or builtins -- Experimental and deprecated features, global settings, and builtins are generally referenced both in the code and in the documentation.

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/contributing/hacking.md`

# Adding experimental or deprecated features, global settings, or builtins

Experimental and deprecated features, global settings, and builtins are generally referenced both in the code and in the documentation.
To prevent duplication or divergence, they are defined in data files, and a script generates the necessary glue.
The data file format is similar to the release notes: it consists of a YAML metadata header, followed by the documentation in Markdown format.

## Related cairns

- [[nix-reference]]
