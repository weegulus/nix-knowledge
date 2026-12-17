+++
name = "lix-man-installation-upgrading"
description = "lix 2.96.0 manual, installation/upgrading.md: Upgrading Lix -- <div class=\"warning\"> FIXME(Lix): does Lix forward to the installer for `nix upgrade-nix`?"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/installation/upgrading.md`

# Upgrading Lix

<div class="warning">

FIXME(Lix): does Lix forward to the installer for `nix upgrade-nix`? Should it, if present? Lix *should* restart the daemon for you [but currently doesn't (issue)](https://git.lix.systems/lix-project/lix/issues/267).

</div>

**For instructions to switch to Lix**, see <https://lix.systems/install>.

Lix may be upgraded by running `nix upgrade-nix` and then restarting the Nix daemon.
