---
source: cairns/determinate-man-development-documentation-the-docroot-variable.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-development-documentation-the-docroot-variable

> determinate 3.24.5-main.59ec5e4 manual, development/documentation.md: The `@docroot@` variable -- `@docroot@` provides a base path for links that occur in reusable snippets or other documentation that doesn't have a base path of its own.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/development/documentation.md`

### The `@docroot@` variable

`@docroot@` provides a base path for links that occur in reusable snippets or other documentation that doesn't have a base path of its own.

If a broken link occurs in a snippet that was inserted into multiple generated files in different directories, use `@docroot@` to reference the `doc/manual/source` directory.

If the `@docroot@` literal appears in an error message from the [`mdbook-linkcheck`] tool, the `@docroot@` replacement needs to be applied to the generated source file that mentions it.
See existing `@docroot@` logic in the [Makefile for the manual].
Regular markdown files used for the manual have a base path of their own and they can use relative paths instead of `@docroot@`.

## Related cairns

- [[nix-reference]]
