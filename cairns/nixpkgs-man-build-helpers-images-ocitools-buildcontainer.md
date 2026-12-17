+++
name = "nixpkgs-man-build-helpers-images-ocitools-buildcontainer"
description = "nixpkgs manual, build-helpers/images/ocitools.section.md: buildContainer -- This function creates an OCI runtime container (consisting of a `config.json` and a root filesystem directory) that runs a single command inside of it."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/images/ocitools.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-pkgs-ociTools-buildContainer

## buildContainer {#ssec-pkgs-ociTools-buildContainer}

This function creates an OCI runtime container (consisting of a `config.json` and a root filesystem directory) that runs a single command inside of it.
The nix store of the container will contain all referenced dependencies of the given command.

This function has an assumption that the container will run on POSIX platforms, and sets configurations (such as the user running the process or certain mounts) according to this assumption.
Because of this, a container built with `buildContainer` will not work on Windows or other non-POSIX platforms without modifications to the container configuration.
These modifications aren't supported by `buildContainer`.

For `linux` platforms, `buildContainer` also configures the following namespaces (see {manpage}`unshare(1)`) to isolate the OCI container from the global namespace:
PID, network, mount, IPC, and UTS.

Note that no user namespace is created, which means that you won't be able to run the container unless you are the `root` user.
