---
source: cairns/lix-man-contributing-deprecated-features-relation-to-language-versioning.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-contributing-deprecated-features-relation-to-language-versioning

> lix 2.96.0 manual, contributing/deprecated-features.md: Relation to language versioning -- Obviously, removing anything breaks backwards compatibility.

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/contributing/deprecated-features.md`

# Relation to language versioning

Obviously, removing anything breaks backwards compatibility.
In an ideal world, we'd have SemVer controls over the language and its features, cleanly allowing us to make breaking changes.
See https://wiki.lix.systems/books/lix-contributors/page/language-versioning and [RFC 137](https://github.com/nixos/rfcs/pull/137) for efforts on that.
However, we do not live in such an ideal world, and currently this goal is so far away, that "just disable it with some back-compat for a couple of years" is the most realistic solution, especially for comparatively minor changes.

## Related cairns

- [[nix-reference]]
