---
source: cairns/lix-man-contributing-hacking-setting-up-the-development-shell.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-contributing-hacking-setting-up-the-development-shell

> lix 2.96.0 manual, contributing/hacking.md: Setting up the development shell -- If you are using Lix or Nix with the [`flakes`] and [`nix-command`] experimental features enabled, the following command will build all dependencies and star...

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/contributing/hacking.md`

### Setting up the development shell

If you are using Lix or Nix with the [`flakes`] and [`nix-command`] experimental features enabled, the following command will build all dependencies and start a shell in which all environment variables are setup for those dependencies to be found:

```bash
$ nix develop
```

That will use the default stdenv for your system. To get a shell with one of the other [supported compilation environments](#compilation-environments), specify its attribute name after a hash (which you may need to quote, depending on your shell):

```bash
$ nix develop ".#native-clangStdenvPackages"
```

For classic Nix, use:

```bash
$ nix-shell -A native-clangStdenvPackages
```

[`flakes`]: https://docs.lix.systems/manual/lix/stable/contributing/experimental-features.html#xp-feature-flakes
[`nix-command`]: https://docs.lix.systems/manual/lix/stable/contributing/experimental-features.html#xp-nix-command

## Related cairns

- [[nix-reference]]
