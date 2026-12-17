---
source: cairns/nixpkgs-man-packages-shell-helpers.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-shell-helpers

> nixpkgs manual, packages/shell-helpers.section.md: Interactive shell helpers -- Some packages provide shell integration to be more useful.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/shell-helpers.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-shell-helpers

# Interactive shell helpers {#sec-shell-helpers}

Some packages provide shell integration to be more useful. But unlike other systems, nix doesn't have a standard `share` directory location. This is why a bunch of `PACKAGE-share` scripts are shipped that print the location of the corresponding shared folder. The current list of such packages is as follows:

- `fzf` : `fzf-share`

E.g. `fzf` can then be used in the `.bashrc` like this:

```bash
source "$(fzf-share)/completion.bash"
source "$(fzf-share)/key-bindings.bash"
```

## Related cairns

- [[nix-reference]]
