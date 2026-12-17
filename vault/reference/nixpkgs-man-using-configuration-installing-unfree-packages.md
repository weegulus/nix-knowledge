---
source: cairns/nixpkgs-man-using-configuration-installing-unfree-packages.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-using-configuration-installing-unfree-packages

> nixpkgs manual, using/configuration.chapter.md: Installing unfree packages -- All users of Nixpkgs are free software users, and many users (and developers) of Nixpkgs want to limit and tightly control their exposure to unfree software.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/using/configuration.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-allow-unfree

## Installing unfree packages {#sec-allow-unfree}

All users of Nixpkgs are free software users, and many users (and developers) of Nixpkgs want to limit and tightly control their exposure to unfree software.
At the same time, many users need (or want) to run some specific pieces of proprietary software.
Nixpkgs includes some expressions for unfree software packages.
By default unfree software cannot be installed and doesn’t show up in searches.

There are several ways to tweak how Nix handles a package which has been marked as unfree.

-   To temporarily allow all unfree packages, you can use an environment variable for a single invocation of the nix tools:

    ```ShellSession
    $ export NIXPKGS_ALLOW_UNFREE=1
    ```

-   To allow specific unfree packages, add their names to your Nixpkgs configuration file:

    ```nix
    {
      allowUnfreePackages = [
        "fence"
        "roon-server"
        "vscode"
      ];
    }
    ```

    `allowUnfreePackages` permits the listed unfree packages.

    In NixOS modules, lists set through `nixpkgs.config.allowUnfreePackages` merge additively across modules. Declare your unfree exceptions in the same modules that triggered them.

    To allow unfree packages programmatically:

    ```nix
    { lib, ... }:
    {
      allowUnfreePredicate = pkg: lib.hasPrefix "roon" (lib.getName pkg);
    }
    ```

    This permits packages such as `roon-bridge` and `roon-server`.

    To combine the list and predicate, set both options:

    ```nix
    { lib, ... }:
    {
      allowUnfreePackages = [
        "fence"
        "vscode"
      ];
      allowUnfreePredicate = pkg: lib.hasPrefix "roon" (lib.getName pkg);
    }
    ```

    This permits unfree packages that match either option.

-   It is also possible to allow and block licenses that are specifically acceptable or not acceptable, using `allowlistedLicenses` and `blocklistedLicenses`, respectively.

    The following example configuration allowlists the licenses `amd` and `wtfpl`:

    ```nix
    {
      allowlistedLicenses = with lib.licenses; [
        amd
        wtfpl
      ];
    }
    ```

    The following example configuration blocklists the `gpl3Only` and `agpl3Only` licenses:

    ```nix
    {
      blocklistedLicenses = with lib.licenses; [
        agpl3Only
        gpl3Only
      ];
    }
    ```

    Note that `allowlistedLicenses` only applies to unfree licenses unless `allowUnfree` is enabled. It is not a generic allowlist for all types of licenses. `blocklistedLicenses` applies to all licenses.

A complete list of licenses can be found in the file [`nixpkgs/lib/licenses/licenses.nix`](https://github.com/NixOS/nixpkgs/blob/master/lib/licenses/licenses.nix) of the nixpkgs tree.

## Related cairns

- [[nix-reference]]
