---
source: cairns/nixpkgs-man-build-helpers-fetchers-requirefile.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-fetchers-requirefile

> nixpkgs manual, build-helpers/fetchers.chapter.md: `requireFile` -- `requireFile` allows requesting files that cannot be fetched automatically, but whose content is known.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/fetchers.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#requirefile

## `requireFile` {#requirefile}

`requireFile` allows requesting files that cannot be fetched automatically, but whose content is known.
This is a useful last-resort workaround for license restrictions that prohibit redistribution, or for downloads that are only accessible after authenticating interactively in a browser.
If the requested file is present in the Nix store, the resulting derivation will not be built, because its expected output is already available.
Otherwise, the builder will run, but fail with a message explaining to the user how to provide the file. The following code, for example:

```nix
requireFile {
  name = "jdk-${version}_linux-x64_bin.tar.gz";
  url = "https://www.oracle.com/java/technologies/javase-jdk11-downloads.html";
  hash = "sha256-lL00+F7jjT71nlKJ7HRQuUQ7kkxVYlZh//5msD8sjeI=";
}
```
results in this error message:
```
***
Unfortunately, we cannot download file jdk-11.0.10_linux-x64_bin.tar.gz automatically.
Please go to https://www.oracle.com/java/technologies/javase-jdk11-downloads.html to download it yourself, and add it to the Nix store
using either
  nix-store --add-fixed sha256 jdk-11.0.10_linux-x64_bin.tar.gz
or
  nix-prefetch-url --type sha256 file:///path/to/jdk-11.0.10_linux-x64_bin.tar.gz

***
```

This function should only be used by non-redistributable software with an unfree license that we need to require the user to download manually.
It produces packages that cannot be built automatically.

## Related cairns

- [[nix-reference]]
