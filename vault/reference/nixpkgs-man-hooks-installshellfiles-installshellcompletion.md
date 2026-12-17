---
source: cairns/nixpkgs-man-hooks-installshellfiles-installshellcompletion.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-installshellfiles-installshellcompletion

> nixpkgs manual, hooks/installShellFiles.section.md: `installShellCompletion` -- The `installShellCompletion` function takes one or more paths to shell completion files.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/installShellFiles.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#installshellfiles-installshellcompletion

## `installShellCompletion` {#installshellfiles-installshellcompletion}

The `installShellCompletion` function takes one or more paths to shell
completion files.

By default it will autodetect the shell type from the completion file extension,
but you may also specify it by passing one of `--bash`, `--fish`, `--zsh`, or
`--nushell`. These flags apply to all paths listed after them (up until another
shell flag is given). Each path may also have a custom installation name
provided by providing a flag `--name NAME` before the path. If this flag is not
provided, zsh completions will be renamed automatically such that `foobar.zsh`
becomes `_foobar`. A root name may be provided for all paths using the flag
`--cmd NAME`; this synthesizes the appropriate name depending on the shell
(e.g. `--cmd foo` will synthesize the name `foo.bash` for bash and `_foo` for
zsh).

## Related cairns

- [[nix-reference]]
