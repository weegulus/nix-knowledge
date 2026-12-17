---
source: cairns/nixos-man-contributing-to-this-manual-code-examples-and-other-commands.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-contributing-to-this-manual-code-examples-and-other-commands

> NixOS manual, contributing-to-this-manual.chapter.md: Code examples and other commands -- In free text names and complete invocations of other commands (e.g.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/contributing-to-this-manual.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#ssec-contributing-nixos-tools-code-examples

### Code examples and other commands {#ssec-contributing-nixos-tools-code-examples}

In free text names and complete invocations of other commands (e.g. `ssh` or `tar -xvf src.tar`) should be marked with `Ic`, fragments of command lines should be marked with `Ql`.

Larger code blocks or those that cannot be shown inline should use indented literal display block markup for their contents, i.e.

```
.Bd -literal -offset indent
...
.Ed
```

Contents of code blocks may be marked up further, e.g. if they refer to arguments that will be substituted into them:

```
.Bd -literal -offset indent
{
  config.networking.hostname = "\c
.Ar hostname Ns \c
";
}
.Ed
```

## Related cairns

- [[nix-reference]]
