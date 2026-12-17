---
source: cairns/nixos-man-development-writing-nixos-tests-adding-python-packages-to-the-test-script.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-writing-nixos-tests-adding-python-packages-to-the-test-script

> NixOS manual, development/writing-nixos-tests.section.md: Adding Python packages to the test script -- When additional Python libraries are required in the test script, they can be added using the parameter `extraPythonPackages`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/writing-nixos-tests.section.md`
url: https://nixos.org/manual/nixos/unstable/#ssec-python-packages-in-test-script

### Adding Python packages to the test script {#ssec-python-packages-in-test-script}

When additional Python libraries are required in the test script, they can be
added using the parameter `extraPythonPackages`. For example, you could add
`numpy` like this:

```nix
{
  extraPythonPackages = p: [ p.numpy ];

  nodes = { };

  # Type checking on extra packages doesn't work yet
  skipTypeCheck = true;

  testScript = ''
    import numpy as np
    assert str(np.zeros(4)) == "[0. 0. 0. 0.]"
  '';
}
```

In that case, `numpy` is chosen from the generic `python3Packages`.

## Related cairns

- [[nix-reference]]
