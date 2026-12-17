---
source: cairns/lix-man-contributing-cli-guideline-tables.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-contributing-cli-guideline-tables

> lix 2.96.0 manual, contributing/cli-guideline.md: Tables -- All commands that are listing certain data can be implemented in some sort of a table.

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/contributing/cli-guideline.md`

## Tables

All commands that are listing certain data can be implemented in some sort of a
table. It’s important that each row of your output is a single ‘entry’ of data.
Never output table borders. It’s noisy and a huge pain for parsing using other
tools such as `grep`.

Be mindful of the screen width. Only show a few columns by default with the
table header, for more the table can be manipulated by the following options:

- `--no-headers`: Show column headers by default but allow to hide them.
- `--columns`: Comma-separated list of column names to add.
- `--sort`: Allow sorting by column. Allow inverse and multi-column sort as well.

## Related cairns

- [[nix-reference]]
