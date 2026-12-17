---
source: cairns/nixpkgs-man-build-helpers-testers-check-that-a-build-fails-and-verify-the-changes-ma-b9d7b4-2.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-testers-check-that-a-build-fails-and-verify-the-changes-ma-b9d7b4-2

> nixpkgs manual, build-helpers/testers.chapter.md: Check that a build fails, and verify the changes made during build -- Re-using the example from `testers.testBuildFailure`, we can see how common checks are made easier and remove the need for `runCommand`:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/testers.chapter.md`

# Check that a build fails, and verify the changes made during build

Re-using the example from [`testers.testBuildFailure`](#ex-testBuildFailure-showingenvironmentchanges), we can see how common checks are made easier and remove the need for `runCommand`:

```nix
testers.testBuildFailure' {
  drv = runCommand "doc-example" { } ''
    echo ok-ish >"$out"
    echo failing though
    exit 3
  '';
  expectedBuilderExitCode = 3;
  expectedBuilderLogEntries = [ "failing though" ];
  script = ''
    grep --silent -F 'ok-ish' "$failed/result"
  '';
}
```

:::

## Related cairns

- [[nix-reference]]
