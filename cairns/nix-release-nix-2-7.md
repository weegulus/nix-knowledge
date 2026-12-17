+++
name = "nix-release-nix-2-7"
description = "nix 2.35.6+jobserver (live) release notes 2.7 -- * Nix will now make some helpful suggestions when you mistype something on the command line."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-2-7"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 2.7 (2022-03-07)

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/release-notes/rl-2.7.md`

# Release 2.7 (2022-03-07)

* Nix will now make some helpful suggestions when you mistype
  something on the command line. For instance, if you type `nix build
  nixpkgs#thunderbrd`, it will suggest `thunderbird`.

* A number of "default" flake output attributes have been
  renamed. These are:

  * `defaultPackage.<system>` → `packages.<system>.default`
  * `defaultApps.<system>` → `apps.<system>.default`
  * `defaultTemplate` → `templates.default`
  * `defaultBundler.<system>` → `bundlers.<system>.default`
  * `overlay` → `overlays.default`
  * `devShell.<system>` → `devShells.<system>.default`

  The old flake output attributes still work, but `nix flake check`
  will warn about them.

* Breaking API change: `nix bundle` now supports bundlers of the form
  `bundler.<system>.<name>= derivation: another-derivation;`. This
  supports additional functionality to inspect evaluation information
  during bundling. A new
  [repository](https://github.com/NixOS/bundlers) has various bundlers
  implemented.

* `nix store ping` now reports the version of the remote Nix daemon.

* `nix flake {init,new}` now display information about which files have been
  created.

* Templates can now define a `welcomeText` attribute, which is printed out by
  `nix flake {init,new} --template <template>`.
