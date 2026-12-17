+++
name = "nix-lib-sources-urltoname"
description = "lib.sources.urlToName -- Transform a URL (or path, or string) into a clean package name."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-sources-urltoname"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.sources.urlToName

source: https://noogle.dev/f/lib/sources/urlToName/ (fetched 2026-12-08T03:46:29Z, noogle's nixpkgs master, not the pin this reference was generated from)

### urlToName

## lib.sources.urlToName

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Transform a URL (or path, or string) into a clean package name.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
urlToName =
    url:
    let
      base = baseNameOf (removeSlashSuffix (last (splitString ":" (toString url))));
      # chop away one git or archive-related extension
      removeExt =
        name:
        let
          matchExt = match "(.*)\\.(git|tar|zip|gz|tgz|bz|tbz|bz2|tbz2|lzma|txz|xz|zstd)$" name;
        in
        if matchExt != null then head matchExt else name;
      # apply function f to string x while the result shrinks
      shrink =
        f: x:
        let
          v = f x;
        in
        if stringLength v < stringLength x then shrink f v else x;
    in
    shrink removeExt base;

```
