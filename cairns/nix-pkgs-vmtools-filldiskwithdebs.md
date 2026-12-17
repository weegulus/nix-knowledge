+++
name = "nix-pkgs-vmtools-filldiskwithdebs"
description = "pkgs.vmTools.fillDiskWithDebs -- Create a filesystem image of the specified size and fill it with a set of Debian packages."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-vmtools-filldiskwithdebs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.vmTools.fillDiskWithDebs

source: https://noogle.dev/f/pkgs/vmTools/fillDiskWithDebs/ (fetched 2026-12-08T04:11:28Z, noogle's nixpkgs master, not the pin this reference was generated from)

### fillDiskWithDebs

## pkgs.vmTools.fillDiskWithDebs

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Create a filesystem image of the specified size and fill it with a set of Debian packages. `debs' must be a list of list of .deb files, namely, the Debian packages grouped together into strongly connected components. See deb/deb-closure.nix.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
fillDiskWithDebs =
    {
      size ? 4096,
      debs,
      name,
      fullName,
      postInstall ? null,
      createRootFS ? defaultCreateRootFS,
      QEMU_OPTS ? "",
      memSize ? 512,
      ...
    }@args:

    runInLinuxVM (
      stdenv.mkDerivation (
        {
          inherit
            name
            postInstall
            QEMU_OPTS
            memSize
            ;

          debsFlat = lib.flatten debs;
          debsGrouped = map toString debs;

          preVM = createEmptyImage { inherit size fullName; };

          buildCommand = ''
            ${createRootFS}

            PATH=$PATH:${
              lib.makeBinPath [
                dpkg
                glibc
                xz
              ]
            }

            # Unpack the .debs.  We do this to prevent pre-install scripts
            # (which have lots of circular dependencies) from barfing.
            echo "unpacking Debs..."

            # Keep directory symlinks such as /bin -> usr/bin on merged-/usr
            # distributions: a package that still ships ./bin/ would otherwise
            # replace the symlink with an empty directory, taking /bin/sh with it.
            for deb in "''${debsFlat[@]}"; do
              echo "$deb..."
              dpkg-deb --fsys-tarfile "$deb" | tar -x --keep-directory-symlink -C /mnt
            done

            # Make the Nix store available in /mnt, because that's where the .debs live.
            mkdir -p /mnt/inst${storeDir}
            ${util-linux}/bin/mount -o bind ${storeDir} /mnt/inst${storeDir}
            ${util-linux}/bin/mount -o bind /proc /mnt/proc
            ${util-linux}/bin/mount -o bind /dev /mnt/dev

            # Misc. files/directories assumed by various packages.
            echo "initialising Dpkg DB..."
            touch /mnt/etc/shells
            touch /mnt/var/lib/dpkg/status
            touch /mnt/var/lib/dpkg/available
            touch /mnt/var/lib/dpkg/diversions

            # Now install the .debs.  This is basically just to register
            # them with dpkg and to make their pre/post-install scripts
            # run.
            echo "installing Debs..."

            export DEBIAN_FRONTEND=noninteractive

            for component in "''${debsGrouped[@]}"; do
              echo
              echo ">>> INSTALLING COMPONENT: $component"
              debs=
              for i in $component; do
                debs="$debs /inst/$i";
              done
              chroot=$(type -tP chroot)

              # Create a fake start-stop-daemon script, as done in debootstrap.
              mv "/mnt/sbin/start-stop-daemon" "/mnt/sbin/start-stop-daemon.REAL"
              echo "#!/bin/true" > "/mnt/sbin/start-stop-daemon"
              chmod 755 "/mnt/sbin/start-stop-daemon"

              PATH=/usr/bin:/bin:/usr/sbin:/sbin $chroot /mnt \
                /usr/bin/dpkg --install --force-all $debs < /dev/null || true

              # Move the real start-stop-daemon back into its place.
              mv "/mnt/sbin/start-stop-daemon.REAL" "/mnt/sbin/start-stop-daemon"
            done

            echo "running post-install script..."
            eval "$postInstall"

            rm /mnt/.debug

            ${util-linux}/bin/umount /mnt/inst${storeDir}
            ${util-linux}/bin/umount /mnt/proc
            ${util-linux}/bin/umount /mnt/dev
            ${util-linux}/bin/umount /mnt
          '';

          passthru = { inherit fullName; };
        }
        // args
      )
    );

```
