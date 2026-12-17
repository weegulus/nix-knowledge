+++
name = "dbus-servicedir-duplication"
description = "NixOS scans dbus service files from both the aggregate system.path and every package's own dir, so many names are read twice and logged as 'Ignoring duplicate name' at error priority. Forcing services.dbus.packages back to the base pair fixes the system bus only."
type = "reference"
tags = ["dbus", "nixos", "systemd", "servicedir", "xdg", "log-noise", "mkForce"]
related = []
status = "migrated"
verified = 2026-09-01
+++

Verified 2026-09-01 by reading `nixos/modules/services/system/dbus.nix` and `pkgs/by-name/ma/makeDBusConf` (`package.nix` and both XSL transforms) from a local nixpkgs clone, counting writers with `git grep`, and comparing the generated `/etc/dbus-1/{system,session}.conf` before and after the change.

## The mechanism, from source

`dbus.nix` line 18 is the only reader: `serviceDirectories = cfg.packages`. Nothing outside the module reads `config.services.dbus.packages` (git grep, zero hits).

The module's own base is two entries:

```nix
services.dbus.packages = [ cfg.dbusPackage config.system.path ];
```

`makeDBusConf` feeds that list into two XSLT transforms whose only output is `system.conf` and `session.conf`. Per entry it emits exactly three lines:

```
<servicedir>  {dir}/share/dbus-1/system-services
<includedir>  {dir}/etc/dbus-1/system.d
<includedir>  {dir}/share/dbus-1/system.d
```

`config.system.path` is the aggregate of `environment.systemPackages`, and its service files are **symlinks into the owning package**. Every other service module also appends its own package. So dbus reads the identical file via two paths and logs `Ignoring duplicate name` at error priority.

The noise scales with how many packages are both in `systemPackages` and listed in `services.dbus.packages`: each adds its own entry on top of `system.path`, and each of its names is then read twice.

## The asymmetry that matters

The two XSL transforms are deliberately different:

- **system**: strips `standard_system_servicedirs`, so the explicit list is the whole story.
- **session**: **keeps** `standard_session_servicedirs`, with an upstream comment saying it is kept because it covers XDG dirs and therefore the user nix profile.

`XDG_DATA_DIRS` contains `/run/current-system/sw/share`, which `readlink -f` resolves to the same directory as the explicit `system-path` servicedir. **So the session bus always double-reads system-path.** Trimming the list cannot fix it. That behaviour is deliberate upstream and load-bearing.

## The fix, and its real blast radius

```nix
# silently drops any dbus package not also present in system.path
services.dbus.packages = lib.mkForce [
  config.services.dbus.dbusPackage
  config.system.path
];
```

It is only safe if `system.path` is a superset of everything dropped, on both axes: no service name and no policy file may exist only in a package dir. Check that before applying. Policy files in `system.path` are symlinks into their owning package, so name equality is content equality by construction.

**The number that bounds the risk** (nixpkgs at the time of reading): 121 nixpkgs modules write `services.dbus.packages`. 100 of them also write `environment.systemPackages`. 21 do not (20 real, one is a release-note false positive). Those 20 are the silent-break set: enabling one later makes its bus files vanish with no error pointing at dbus.

Two of the 20 turned out safe for reasons that had to be checked, not assumed: `config/xdg/portal` is covered by system.path and all four portal units run; `virtualisation/libvirtd` **ships zero dbus files at all** (all four dirs empty) and is systemd-socket-activated, so it appears in the risk list contributing nothing.

## Result

After the change the system bus config has just the two base entries, with no duplicate names and no errors. The session bus still logs duplicates on each reload from the XDG overlap described above: the change fixes the system bus only.
