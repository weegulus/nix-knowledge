---
source: cairns/nix-man-development-testing-using-the-ci-generated-installer-for-manual-testin-81fc6a.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-testing-using-the-ci-generated-installer-for-manual-testin-81fc6a

> nix 2.35.6+jobserver (live) manual, development/testing.md: Using the CI-generated installer for manual testing -- After the CI run completes, you can check the output to extract the installer artifact: 1.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/testing.md`
url: https://nix.dev/manual/nix/latest/development/testing.html

### Using the CI-generated installer for manual testing

After the CI run completes, you can check the output to extract the installer artifact:
1. Click into the detailed view of the CI run.
2. Scroll down to `Artifacts` section.
3. Download the corresponding installer artifact (`installer-darwin` for `aarch64-darwin` and `installer-linux` for `x86_64-linux`).
4. Unpack the downloaded `.zip` artifact.
5. To generate an install command, plug the path to the unpacked artifact into this template:

    ```console
    sh <path/to/artifact>/install --tarball-url-prefix file://<path/to/artifact>
    ```

## Related cairns

- [[nix-reference]]
