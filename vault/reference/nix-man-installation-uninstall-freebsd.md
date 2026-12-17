---
source: cairns/nix-man-installation-uninstall-freebsd.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-installation-uninstall-freebsd

> nix 2.35.6+jobserver (live) manual, installation/uninstall.md: FreeBSD -- 1.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/installation/uninstall.md`
url: https://nix.dev/manual/nix/latest/installation/uninstall.html

### FreeBSD

1. Stop and remove the Nix daemon service:

   ```console
   sudo service nix-daemon stop
   sudo rm -f /usr/local/etc/rc.d/nix-daemon
   sudo sysrc -x nix_daemon_enable
   ```

2. Remove files created by Nix:

   ```console
   sudo rm -rf /etc/nix /usr/local/etc/profile.d/nix.sh /nix ~/.local/share/nix ~/.local/state/nix ~/.cache/nix ~/.nix-defexpr ~/.nix-profile ~/.nix-channels ~root/.nix-channels ~root/.nix-defexpr ~root/.nix-profile ~root/.cache/nix
   ```

3. Remove build users and their group:

   ```console
   for i in $(seq 1 32); do
     sudo pw userdel nixbld$i
   done
   sudo pw groupdel nixbld
   ```

4. There may also be references to Nix in:
   - `/usr/local/etc/bashrc`
   - `/usr/local/etc/zshrc`
   - Shell configuration files in users' home directories

   which you may remove.

## Related cairns

- [[nix-reference]]
