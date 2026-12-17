---
source: cairns/nixpkgs-man-languages-frameworks-tcl-using-tclrequirescheck.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-tcl-using-tclrequirescheck

> nixpkgs manual, languages-frameworks/tcl.section.md: Using tclRequiresCheck -- Although unit tests are highly preferred to validate correctness of a package, not all packages have test suites that can be run easily, and some have none a...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/tcl.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#using-tclrequirescheck

### Using tclRequiresCheck {#using-tclrequirescheck}

Although unit tests are highly preferred to validate correctness of a package, not
all packages have test suites that can be run easily, and some have none at all.
To help ensure the package still works, [`tclRequiresCheck`](#using-tclrequirescheck) can attempt to `package require`
the listed modules.

```nix
{
  tclRequiresCheck = [
    "json"
    "doctools"
  ];
}
```

roughly translates to:

```nix
{
  preDist = ''
    TCLLIBPATH="$out/lib $TCLLIBPATH"
    tclsh <<<'exit [catch {package require json; package require doctools}]'
  '';
}
```

However, this is done in its own phase, and not dependent on whether [`doCheck = true;`](#var-stdenv-doCheck).

This can also be useful in verifying that the package doesn't assume commonly
present packages (e.g. `tcllib`).

## Related cairns

- [[nix-reference]]
