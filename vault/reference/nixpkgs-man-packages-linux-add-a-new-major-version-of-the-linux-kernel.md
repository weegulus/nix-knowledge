---
source: cairns/nixpkgs-man-packages-linux-add-a-new-major-version-of-the-linux-kernel.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-linux-add-a-new-major-version-of-the-linux-kernel

> nixpkgs manual, packages/linux.section.md: Add a new (major) version of the Linux kernel -- * When running `./pkgs/os-specific/linux/kernel/update.sh`, new kernel majors get discovered automatically.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/linux.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-linux-add-new-kernel-version

### Add a new (major) version of the Linux kernel {#sec-linux-add-new-kernel-version}

* When running `./pkgs/os-specific/linux/kernel/update.sh`, new kernel majors get discovered automatically.
* Prepare all Nix expressions for the new kernel
  * Instantiate the new kernel in `pkgs/top-level/linux-kernels.nix` in the `kernels`-section.
    ```nix
    {
      linux_X_Y = callPackage ../os-specific/linux/kernel/mainline.nix {
        branch = "X.Y";
        kernelPatches = [
          # any new patches required (it makes to look which patches are used by its predecessor)
        ];
      };
    }
    ```
  * Instantiate the package-set in `vanillaPackages`:
    ```nix
    {
      linux_X_Y = recurseIntoAttrs (packagesFor kernels.linux_X_Y);
    }
    ```
  * Update `linux_latest` to the new attribute.
* __SQUASH__ the changes into the `linux: init at …` commit.

## Related cairns

- [[nix-reference]]
