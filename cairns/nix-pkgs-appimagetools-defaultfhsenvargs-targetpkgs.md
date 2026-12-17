+++
name = "nix-pkgs-appimagetools-defaultfhsenvargs-targetpkgs"
description = "pkgs.appimageTools.defaultFhsEnvArgs.targetPkgs -- Most of the packages were taken from the Steam chroot Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-appimagetools-defaultfhsenvargs-targetpkgs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.appimageTools.defaultFhsEnvArgs.targetPkgs

source: https://noogle.dev/f/pkgs/appimageTools/defaultFhsEnvArgs/targetPkgs/ (fetched 2026-12-08T03:55:53Z, noogle's nixpkgs master, not the pin this reference was generated from)

### targetPkgs

## pkgs.appimageTools.defaultFhsEnvArgs.targetPkgs

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Most of the packages were taken from the Steam chroot

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
targetPkgs =
      pkgs: with pkgs; [
        gtk3
        bashInteractive
        zenity
        xrandr
        which
        perl
        xdg-user-dirs # flutter desktop apps
        xdg-utils
        iana-etc
        krb5
        gsettings-desktop-schemas
        hicolor-icon-theme # dont show a gtk warning about hicolor not being installed

        # libraries not on the upstream include list, but nevertheless expected
        # by at least one appimage
        libsecret # For bitwarden, appimage is x86_64 only
      ];

```
