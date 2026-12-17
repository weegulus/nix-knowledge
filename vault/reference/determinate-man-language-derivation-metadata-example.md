---
source: cairns/determinate-man-language-derivation-metadata-example.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-language-derivation-metadata-example

> determinate 3.24.5-main.59ec5e4 manual, language/derivation-metadata.md: Example --

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/language/derivation-metadata.md`

## Example

```nix
builtins.derivationWithMeta {
  name = "hello";
  system = builtins.currentSystem;
  builder = "/bin/sh";
  args = [ "-c" "echo hello > $out" ];
  __meta = {
    description = "Prints a greeting";
    license = "MIT";
  };
}
```

When you've built this derivation, [`nix provenance show`](@docroot@/command-ref/new-cli/nix3-provenance-show.md) can display this metadata:

```console
$ nix provenance show /nix/store/9388r86smd1v928zp59rwrn43mm2z4id-hello
/nix/store/9388r86smd1v928zp59rwrn43mm2z4id-hello
← built from derivation /nix/store/7j0yix78mp3cz0yxmkaki79f92x03v5a-hello.drv (output out) on my-machine for x86_64-linux
← with derivation metadata
  {
    "description": "Prints a greeting",
    "license": "MIT"
  }
```

The metadata also appears under the [`provenance`](@docroot@/protocols/json/provenance.md) field in the output of [`nix path-info --json`](@docroot@/command-ref/new-cli/nix3-path-info.md).

## Related cairns

- [[nix-reference]]
