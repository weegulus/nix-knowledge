---
source: cairns/nixpkgs-man-languages-frameworks-python-how-to-override-a-python-package-from-configuratio-df2742.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-python-how-to-override-a-python-package-from-configuratio-df2742

> nixpkgs manual, languages-frameworks/python.section.md: How to override a Python package from `configuration.nix`? -- If you need to change a package's attribute(s) from `configuration.nix` you could do:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/python.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#how-to-override-a-python-package-from-configuration.nix

### How to override a Python package from `configuration.nix`? {#how-to-override-a-python-package-from-configuration.nix}

If you need to change a package's attribute(s) from `configuration.nix` you could do:

```nix
{
  nixpkgs.config.packageOverrides = final: _: {
    python3Packages = super.python3Packages.overrideScope (pySuper: {
      twisted = pySuper.twisted.overridePythonAttrs {
        src = final.fetchPypi {
          pname = "Twisted";
          version = "19.10.0";
          hash = "sha256-c5S6fycq5yKnTz2Wnc9Zm8TvCTvDkgOHSKSQ8XJKUV0=";
          extension = "tar.bz2";
        };
      };
    });
  };
}
```

`python3Packages.twisted` is now globally overridden.
All packages and also all NixOS services that reference `twisted`
(such as `services.buildbot-worker`) now use the new definition.
Note that `python-super` refers to the old package set and `python-self`
to the new, overridden version.

To modify only a Python package set instead of a whole Python derivation, use
this snippet:

```nix
{
  myPythonPackages = python3Packages.overrideScope (final: super: { twisted = <...>; });
}
```

## Related cairns

- [[nix-reference]]
