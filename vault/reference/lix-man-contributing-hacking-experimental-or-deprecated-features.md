---
source: cairns/lix-man-contributing-hacking-experimental-or-deprecated-features.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-contributing-hacking-experimental-or-deprecated-features

> lix 2.96.0 manual, contributing/hacking.md: Experimental or deprecated features -- Experimental and deprecated features support the following metadata properties: * `name` (required): user-facing name of the feature, to be used in `nix.conf...

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/contributing/hacking.md`

## Experimental or deprecated features

Experimental and deprecated features support the following metadata properties:
* `name` (required): user-facing name of the feature, to be used in `nix.conf` options and on the command line.
  This should also be the stem of the file name (with extension `md`).
* `internalName` (required): identifier used to refer to the feature inside the C++ code.

Experimental feature data files should live in `lix/libutil/experimental-features`, and deprecated features in `lix/libutil/deprecated-features`.
They must be listed in the `experimental_feature_definitions` or `deprecated_feature_definitions` lists in `lix/libutil/meson.build` respectively to be considered by the build system.

## Related cairns

- [[nix-reference]]
