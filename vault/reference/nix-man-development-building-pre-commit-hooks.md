---
source: cairns/nix-man-development-building-pre-commit-hooks.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-building-pre-commit-hooks

> nix 2.35.6+jobserver (live) manual, development/building.md: Pre-commit hooks -- If you'd like to run the formatters before every commit, install the hooks:

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/building.md`
url: https://nix.dev/manual/nix/latest/development/building.html

### Pre-commit hooks

If you'd like to run the formatters before every commit, install the hooks:

```
pre-commit-hooks-install
```

This installs [pre-commit](https://pre-commit.com) using [cachix/git-hooks.nix](https://github.com/cachix/git-hooks.nix).

When making a commit, pay attention to the console output.
If it fails, run `git add --patch` to approve the suggestions _and commit again_.

To refresh pre-commit hook's config file, do the following:
1. Exit the development shell and start it again by running `nix develop`.
2. If you also use the pre-commit hook, also run `pre-commit-hooks-install` again.

## Related cairns

- [[nix-reference]]
