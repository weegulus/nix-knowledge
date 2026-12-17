---
source: cairns/nix-man-installation-uninstall-linux.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-installation-uninstall-linux

> nix 2.35.6+jobserver (live) manual, installation/uninstall.md: Linux -- If you are on Linux with systemd: 1.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/installation/uninstall.md`
url: https://nix.dev/manual/nix/latest/installation/uninstall.html

### Linux

If you are on Linux with systemd:

1. Remove the Nix daemon service:

   ```console
   sudo systemctl stop nix-daemon.service
   sudo systemctl disable nix-daemon.socket nix-daemon.service
   sudo systemctl daemon-reload
   ```

2. Remove files created by Nix:

   ```console
   sudo rm -rf /etc/nix /etc/profile.d/nix.sh /etc/tmpfiles.d/nix-daemon.conf /nix ~/.local/share/nix ~/.local/state/nix ~/.cache/nix ~/.nix-defexpr ~/.nix-profile ~/.nix-channels ~root/.nix-channels ~root/.nix-defexpr ~root/.nix-profile ~root/.cache/nix
   ```

3. Remove build users and their group:

   ```console
   for i in $(seq 1 32); do
     sudo userdel nixbld$i
   done
   sudo groupdel nixbld
   ```

4. There may also be references to Nix in
   - `/etc/bash.bashrc`
   - `/etc/bashrc`
   - `/etc/profile`
   - `/etc/zsh/zshrc`
   - `/etc/zshrc`

   which you may remove.

## Related cairns

- [[nix-reference]]
