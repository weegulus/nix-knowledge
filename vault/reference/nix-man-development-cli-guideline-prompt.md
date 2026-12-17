---
source: cairns/nix-man-development-cli-guideline-prompt.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-cli-guideline-prompt

> nix 2.35.6+jobserver (live) manual, development/cli-guideline.md: Prompt -- In some situations we need to prompt the user and inform the user about what is going to happen.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/cli-guideline.md`
url: https://nix.dev/manual/nix/latest/development/cli-guideline.html

### Prompt

In some situations we need to prompt the user and inform the user about what is
going to happen.

```shell
$ nix build --option substitutors https://cache.example.org
------------------------------------------------------------------------
  Warning! A security related question needs to be answered.
------------------------------------------------------------------------
  The following substitutors will be used to in `my-project`:
    - https://cache.example.org

  Do you allow `my-project` to use above mentioned substitutors?
    [y/N] |> y
```

## Related cairns

- [[nix-reference]]
