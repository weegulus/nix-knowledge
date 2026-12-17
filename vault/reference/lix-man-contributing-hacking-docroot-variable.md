---
source: cairns/lix-man-contributing-hacking-docroot-variable.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-contributing-hacking-docroot-variable

> lix 2.96.0 manual, contributing/hacking.md: `@\docroot\@` variable -- `@\docroot\@` provides a base path for links that occur in reusable snippets or other documentation that doesn't have a base path of its own.

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/contributing/hacking.md`

### `@\docroot\@` variable

`@\docroot\@` provides a base path for links that occur in reusable snippets or other documentation that doesn't have a base path of its own.

If a broken link occurs in a snippet that was inserted into multiple generated files in different directories, use `@\docroot\@` to reference the `doc/manual/src` directory.

If the `@\docroot\@` literal appears in an error message from the `mdbook-linkcheck` tool, the `@\docroot\@` replacement needs to be applied to the generated source file that mentions it.
See existing `@\docroot\@` logic in `doc/manual/substitute.py`.
Regular markdown files used for the manual have a base path of their own and they can use relative paths instead of `@\docroot\@`.

## Related cairns

- [[nix-reference]]
