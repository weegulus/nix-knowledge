---
source: cairns/lix-man-installation-upgrading.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-installation-upgrading

> lix 2.96.0 manual, installation/upgrading.md: Upgrading Lix -- <div class="warning"> FIXME(Lix): does Lix forward to the installer for `nix upgrade-nix`?

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/installation/upgrading.md`

# Upgrading Lix

<div class="warning">

FIXME(Lix): does Lix forward to the installer for `nix upgrade-nix`? Should it, if present? Lix *should* restart the daemon for you [but currently doesn't (issue)](https://git.lix.systems/lix-project/lix/issues/267).

</div>

**For instructions to switch to Lix**, see <https://lix.systems/install>.

Lix may be upgraded by running `nix upgrade-nix` and then restarting the Nix daemon.

## Related cairns

- [[nix-reference]]
