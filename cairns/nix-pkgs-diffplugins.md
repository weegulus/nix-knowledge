+++
name = "nix-pkgs-diffplugins"
description = "pkgs.diffPlugins -- Takes a list of expected plugin names and compares it to the found plugins given in the file, one plugin per line."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-diffplugins"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.diffPlugins

source: https://noogle.dev/f/pkgs/diffPlugins/ (fetched 2026-12-08T03:59:35Z, noogle's nixpkgs master, not the pin this reference was generated from)

### diffPlugins

## pkgs.diffPlugins

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Takes a list of expected plugin names and compares it to the found plugins given in the file, one plugin per line. If the lists differ, the build fails with a nice message.

This is helpful to ensure maintainers don’t miss the addition or removal of a plugin.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
diffPlugins = expectedPlugins: foundPluginsFilePath: ''
    # sort both lists first
    plugins_expected=$(mktemp)
    (${lib.concatMapStrings (s: "echo \"${s}\";") expectedPlugins}) \
      | sort -u > "$plugins_expected"
    plugins_found=$(mktemp)
    sort -u "${foundPluginsFilePath}" > "$plugins_found"

    if ! mismatches="$(diff -y "$plugins_expected" "$plugins_found")"; then
      echo "The the list of expected plugins (left side) doesn't match" \
          "the list of plugins we found (right side):" >&2
      echo "$mismatches" >&2
      exit 1
    fi
  '';

```
