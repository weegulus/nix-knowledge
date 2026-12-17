---
source: cairns/nixos-man-development-running-nixos-tests-interactively-graphical-tests.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-running-nixos-tests-interactively-graphical-tests

> NixOS manual, development/running-nixos-tests-interactively.section.md: Graphical tests -- For `systemd-nspawn` containers with X11 enabled, `.driverInteractive` opens TigerVNC once the X server is ready.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/running-nixos-tests-interactively.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-nixos-test-interactive-graphical

## Graphical tests {#sec-nixos-test-interactive-graphical}

For `systemd-nspawn` containers with X11 enabled, `.driverInteractive` opens
TigerVNC once the X server is ready. It connects to the container's default
X11 display through an x11vnc Unix socket in the shared directory and accepts
keyboard and mouse input.
Closing the viewer leaves the container running.

Because the nspawn driver runs as root, preserve the host graphical-session
variables when starting it. For X11, use:

```ShellSession
$ sudo --preserve-env=DISPLAY,XAUTHORITY \
    ./result/bin/nixos-test-driver
```

For a Wayland host session, use:

```ShellSession
$ sudo --preserve-env=WAYLAND_DISPLAY,XDG_RUNTIME_DIR \
    ./result/bin/nixos-test-driver
```

If neither `DISPLAY` nor `WAYLAND_DISPLAY` is set, the driver skips the viewer.
Ordinary test runs do not start a VNC server or viewer.

## Related cairns

- [[nix-reference]]
