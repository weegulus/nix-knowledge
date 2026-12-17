+++
name = "nix-pkgs-dockertools-mkpurelayer"
description = "pkgs.dockerTools.mkPureLayer -- Create a \"layer\" (set of files)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-dockertools-mkpurelayer"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.dockerTools.mkPureLayer

source: https://noogle.dev/f/pkgs/dockerTools/mkPureLayer/ (fetched 2026-12-08T03:59:51Z, noogle's nixpkgs master, not the pin this reference was generated from)

### mkPureLayer

## pkgs.dockerTools.mkPureLayer

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Create a "layer" (set of files).

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
mkPureLayer =
    {
      # Name of the layer
      name,
      # JSON containing configuration and metadata for this layer.
      baseJson,
      # Files to add to the layer.
      copyToRoot ? null,
      # When copying the contents into the image, preserve symlinks to
      # directories (see `rsync -K`).  Otherwise, transform those symlinks
      # into directories.
      keepContentsDirlinks ? false,
      # Additional commands to run on the layer before it is tar'd up.
      extraCommands ? "",
      nativeBuildInputs ? [ ],
      uid ? 0,
      gid ? 0,
    }:
    runCommand "docker-layer-${name}"
      {
        inherit baseJson extraCommands;
        contents = copyToRoot;
        nativeBuildInputs = [
          jshon
          rsync
          tarsum
        ]
        ++ nativeBuildInputs;
      }
      ''
        mkdir layer
        if [[ -n "$contents" ]]; then
          echo "Adding contents..."
          for item in $contents; do
            echo "Adding $item"
            rsync -a${if keepContentsDirlinks then "K" else "k"} --chown=0:0 $item/ layer/
          done
        else
          echo "No contents to add to layer."
        fi

        chmod ug+w layer

        if [[ -n "$extraCommands" ]]; then
          (cd layer; eval "$extraCommands")
        fi

        # Tar up the layer and throw it into 'layer.tar'.
        echo "Packing layer..."
        mkdir $out
        tarhash=$(tar -C layer --hard-dereference --sort=name --mtime="@$SOURCE_DATE_EPOCH" --owner=${toString uid} --group=${toString gid} -cf - . | tee -p $out/layer.tar | tarsum)

        # Add a 'checksum' field to the JSON, with the value set to the
        # checksum of the tarball.
        cat ${baseJson} | jshon -s "$tarhash" -i checksum > $out/json

        # Indicate to docker that we're using schema version 1.0.
        echo -n "1.0" > $out/VERSION

        echo "Finished building layer '${name}'"
      '';

```
