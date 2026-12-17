+++
name = "nix-pkgs-appimagetools-defaultfhsenvargs-multipkgs"
description = "pkgs.appimageTools.defaultFhsEnvArgs.multiPkgs -- https://github.com/AppImage/pkg2appimage/blob/master/excludelist Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-appimagetools-defaultfhsenvargs-multipkgs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.appimageTools.defaultFhsEnvArgs.multiPkgs

source: https://noogle.dev/f/pkgs/appimageTools/defaultFhsEnvArgs/multiPkgs/ (fetched 2026-12-08T03:55:52Z, noogle's nixpkgs master, not the pin this reference was generated from)

### multiPkgs

## pkgs.appimageTools.defaultFhsEnvArgs.multiPkgs

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

https://github.com/AppImage/pkg2appimage/blob/master/excludelist

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
multiPkgs =
      pkgs: with pkgs; [
        desktop-file-utils
        libxcomposite
        libxtst
        libxrandr
        libxext
        libx11
        libxfixes
        libGL

        gst_all_1.gstreamer
        gst_all_1.gst-plugins-ugly
        gst_all_1.gst-plugins-base
        libdrm
        xkeyboard-config
        libpciaccess

        glib
        bzip2
        zlib
        gdk-pixbuf

        libxinerama
        libxdamage
        libxcursor
        libxrender
        libxscrnsaver
        libxxf86vm
        libxi
        libsm
        libice
        freetype
        curlWithGnuTls
        nspr
        nss
        fontconfig
        cairo
        pango
        expat
        dbus
        cups
        libcap
        SDL2
        libusb1
        udev
        dbus-glib
        atk
        at-spi2-atk
        libudev0-shim

        libxt
        libxmu
        libxcb
        libxcb-util
        libxcb-wm
        libxcb-image
        libxcb-keysyms
        libxcb-render-util
        libGLU
        libuuid
        libogg
        libvorbis
        SDL2_image
        glew_1_10
        openssl
        libidn
        onetbb
        wayland
        libgbm
        libxkbcommon
        vulkan-loader

        flac
        libglut
        libjpeg
        libpulseaudio
        libsamplerate
        libmikmod
        libthai
        libtheora
        libtiff
        pixman
        speex
        SDL2_ttf
        SDL2_mixer
        libcaca
        libcanberra
        libvpx
        librsvg
        libxft
        libvdpau
        alsa-lib

        harfbuzz
        e2fsprogs
        libgpg-error
        keyutils.lib
        libjack2
        fribidi
        p11-kit

        gmp

        # libraries not on the upstream include list, but nevertheless expected
        # by at least one appimage
        libtool.lib # for Synfigstudio
        at-spi2-core
        pciutils # for FreeCAD
        pipewire # immersed-vr wayland support
        libmpg123 # Slippi launcher
        brotli # TwitchDropsMiner
      ];

```
