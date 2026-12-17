---
source: cairns/nix-man-development-cli-guideline-next-steps.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-cli-guideline-next-steps

> nix 2.35.6+jobserver (live) manual, development/cli-guideline.md: Next steps -- It can be invaluable to newcomers to show what a possible next steps and what is the usual development workflow with Nix.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/cli-guideline.md`
url: https://nix.dev/manual/nix/latest/development/cli-guideline.html

### Next steps

It can be invaluable to newcomers to show what a possible next steps and what
is the usual development workflow with Nix. For example:


```shell
$ nix init --template=template#python
Initializing project `template#python`
          in `/home/USER/dev/new-project`

  Next steps
    |> nix develop   -- to enter development environment
    |> nix build     -- to build your project
```

## Related cairns

- [[nix-reference]]
