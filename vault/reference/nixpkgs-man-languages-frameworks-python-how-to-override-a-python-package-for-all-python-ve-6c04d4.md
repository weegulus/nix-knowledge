---
source: cairns/nixpkgs-man-languages-frameworks-python-how-to-override-a-python-package-for-all-python-ve-6c04d4.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-python-how-to-override-a-python-package-for-all-python-ve-6c04d4

> nixpkgs manual, languages-frameworks/python.section.md: How to override a Python package for all Python versions using extensions? -- The following overlay overrides the call to `buildPythonPackage` for the `foo` package for all interpreters by appending a Python extension to the `pythonPac...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/python.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#how-to-override-a-python-package-for-all-python-versions-using-extensions

### How to override a Python package for all Python versions using extensions? {#how-to-override-a-python-package-for-all-python-versions-using-extensions}

The following overlay overrides the call to [`buildPythonPackage`](#buildpythonpackage-function) for the
`foo` package for all interpreters by appending a Python extension to the
`pythonPackagesExtensions` list of extensions.

```nix
final: prev: {
  pythonPackagesExtensions = prev.pythonPackagesExtensions ++ [
    (python-final: python-prev: {
      foo = python-prev.foo.overridePythonAttrs (oldAttrs: {
        # ...
      });
    })
  ];
}
```

## Related cairns

- [[nix-reference]]
