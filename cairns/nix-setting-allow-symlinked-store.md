+++
name = "nix-setting-allow-symlinked-store"
description = "nix.conf setting allow-symlinked-store -- If set to `true`, Nix stops complaining if the store directory (typically `/nix/store`) contains symlink components."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-allow-symlinked-store"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: allow-symlinked-store

`allow-symlinked-store = ...` in nix.conf, `--allow-symlinked-store` / `--option allow-symlinked-store ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `false` |  |
| nix 2.36.0 | yes | `false` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `false` |  |
| lix 2.95.4 | yes | `false` |  |
| lix 2.96.0 | yes | `false` |  |
| manix 2.37.0pre-5cc4538 | yes | `false` |  |
| nixdram 2.36.0-4 | yes | `false` |  |
| nixsuper 2.35.0pre-b327961 | yes | `false` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

If set to `true`, Nix stops complaining if the store directory
(typically `/nix/store`) contains symlink components.

This risks making some builds "impure" because builders sometimes
"canonicalise" paths by resolving all symlink components. Problems
occur if those builds are then deployed to machines where /nix/store
resolves to a different location from that of the build machine. You
can enable this setting if you are sure you're not going to do that.

## doc (lix 2.95.4, lix 2.96.0)

If set to `true`, Lix will stop complaining if the store directory
(typically /nix/store) contains symlink components.

This risks making some builds "impure" because builders sometimes
"canonicalise" paths by resolving all symlink components. Problems
occur if those builds are then deployed to machines where /nix/store
resolves to a different location from that of the build machine. You
can enable this setting if you are sure you're not going to do that.
