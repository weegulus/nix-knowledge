---
source: cairns/nixos-man-installation-installing-partitioning-and-formatting.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-installation-installing-partitioning-and-formatting

> NixOS manual, installation/installing.chapter.md: Partitioning and formatting -- [] <!-- legacy anchor --> The NixOS installer doesn't do any partitioning or formatting, so you need to do that yourself.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/installation/installing.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-installation-manual-partitioning

### Partitioning and formatting {#sec-installation-manual-partitioning}
[]{#sec-installation-partitioning} <!-- legacy anchor -->

The NixOS installer doesn't do any partitioning or formatting, so you
need to do that yourself.

The NixOS installer ships with multiple partitioning tools. The examples
below use `parted`, but also provides `fdisk`, `gdisk`, `cfdisk`, and
`cgdisk`.

Use the command 'lsblk' to find the name of your 'disk' device.

The recommended partition scheme differs depending if the computer uses
*Legacy Boot* or *UEFI*.

#### UEFI (GPT) {#sec-installation-manual-partitioning-UEFI}
[]{#sec-installation-partitioning-UEFI} <!-- legacy anchor -->

Here's an example partition scheme for UEFI, using `/dev/sda` as the
device.

::: {.note}
You can safely ignore `parted`'s informational message about needing to
update /etc/fstab.
:::

1.  Create a *GPT* partition table.

    ```ShellSession
    # parted /dev/sda -- mklabel gpt
    ```

2.  Add the *root* partition. This will fill the disk except for the end
    part, where the swap will live, and the space left in front (512MiB)
    which will be used by the boot partition.

    ```ShellSession
    # parted /dev/sda -- mkpart root ext4 512MB -8GB
    ```

3.  Next, add a *swap* partition. The size required will vary according
    to needs, here a 8GB one is created.

    ```ShellSession
    # parted /dev/sda -- mkpart swap linux-swap -8GB 100%
    ```

    ::: {.note}
    The swap partition size rules are no different than for other Linux
    distributions.
    :::

4.  Finally, the *boot* partition. NixOS by default uses the ESP (EFI
    system partition) as its */boot* partition. It uses the initially
    reserved 512MiB at the start of the disk.

    ```ShellSession
    # parted /dev/sda -- mkpart ESP fat32 1MB 512MB
    # parted /dev/sda -- set 3 esp on
    ```
    ::: {.note}
    In case you decided to not create a swap partition, replace `3` by `2`. To be sure of the id number of ESP, run `parted --list`.
    :::

Once complete, you can follow with
[](#sec-installation-manual-partitioning-formatting).

#### Legacy Boot (MBR) {#sec-installation-manual-partitioning-MBR}
[]{#sec-installation-partitioning-MBR} <!-- legacy anchor -->

Here's an example partition scheme for Legacy Boot, using `/dev/sda` as
the device.

::: {.note}
You can safely ignore `parted`'s informational message about needing to
update /etc/fstab.
:::

1.  Create a *MBR* partition table.

    ```ShellSession
    # parted /dev/sda -- mklabel msdos
    ```

2.  Add the *root* partition. This will fill the disk except for the
    end part, where the swap will live.

    ```ShellSession
    # parted /dev/sda -- mkpart primary 1MB -8GB
    ```

3.  Set the root partition's boot flag to on. This allows the disk to be booted from.

    ```ShellSession
    # parted /dev/sda -- set 1 boot on
    ```

4.  Finally, add a *swap* partition. The size required will vary
    according to needs, here a 8GB one is created.

    ```ShellSession
    # parted /dev/sda -- mkpart primary linux-swap -8GB 100%
    ```

    ::: {.note}
    The swap partition size rules are no different than for other Linux
    distributions.
    :::

Once complete, you can follow with
[](#sec-installation-manual-partitioning-formatting).

#### Formatting {#sec-installation-manual-partitioning-formatting}
[]{#sec-installation-partitioning-formatting} <!-- legacy anchor -->


::: {.note}
If you want to create LVM volumes, encrypted filesystem, or RAID devices,
do it now before formatting.

-   For creating LVM volumes, the LVM commands, e.g., `pvcreate`,
    `vgcreate`, and `lvcreate`.

-   For creating an encrypted filesystem for your *root* partition see
    [LUKS encryption](#sec-luks-file-systems).

-   For creating software RAID devices, use `mdadm`.
:::

Use the following commands:

-   For creating an ext4 partition:

    ```ShellSession
    # mkfs.ext4 -L nixos -i 8192 /dev/sda1
    ```

    This creates an ext4 partition at `/dev/sda1`, adds the label "nixos"
    and `-i` configures our recommended bytes-per-inode ratio.

    ::: {.note}
    Nix stores contain a large amount of small files which may exhaust the
    default ext4 inode allocation.
    The recommended lower bytes-per-inode ratio costs roughly 1.6% of usable
    space but doubles the number of inodes, allowing the partition to store
    twice as many files.
    :::

-   For creating swap partitions:

    ```ShellSession
    # mkswap -L swap /dev/sda2
    ```

    Again `-L` is used to add the "swap" Label to the partition.

-   **UEFI systems**:

    For creating boot partitions:

    ```ShellSession
    # mkfs.fat -F 32 -n boot /dev/sda3
    ```

    The `-F 32` flag selects the FAT32 filesystem and `-n` assigns the "boot"
    label to the partition.

## Related cairns

- [[nix-reference]]
