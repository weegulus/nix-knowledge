---
source: cairns/nixpkgs-man-languages-frameworks-lisp-the-90-use-case-example.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-lisp-the-90-use-case-example

> nixpkgs manual, languages-frameworks/lisp.section.md: The 90% use case example -- The most common way to use the library is to run ad-hoc wrappers like this: `nix-shell -p 'sbcl.withPackages (ps: with ps; [ alexandria ])'` Then, in a shell:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/lisp.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#lisp-use-case-example

## The 90% use case example {#lisp-use-case-example}

The most common way to use the library is to run ad-hoc wrappers like this:

`nix-shell -p 'sbcl.withPackages (ps: with ps; [ alexandria ])'`

Then, in a shell:

```
$ sbcl
* (load (sb-ext:posix-getenv "ASDF"))
* (asdf:load-system 'alexandria)
```

Also one can create a `pkgs.mkShell` environment in `shell.nix`/`flake.nix`:

```nix
let
  sbcl' = sbcl.withPackages (ps: [ ps.alexandria ]);
in
mkShell { packages = [ sbcl' ]; }
```

Such a Lisp can be now used e.g. to compile your sources:

```nix
{
  buildPhase = ''
    runHook preBuild

    ${lib.getExe sbcl'} --load my-build-file.lisp

    runHook postBuild
  '';
}
```

## Related cairns

- [[nix-reference]]
