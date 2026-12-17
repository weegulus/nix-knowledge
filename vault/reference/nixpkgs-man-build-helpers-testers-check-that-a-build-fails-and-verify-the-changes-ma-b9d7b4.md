---
source: cairns/nixpkgs-man-build-helpers-testers-check-that-a-build-fails-and-verify-the-changes-ma-b9d7b4.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-testers-check-that-a-build-fails-and-verify-the-changes-ma-b9d7b4

> nixpkgs manual, build-helpers/testers.chapter.md: Check that a build fails, and verify the changes made during build --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/testers.chapter.md`

# Check that a build fails, and verify the changes made during build

```nix
runCommand "example"
  {
    failed = testers.testBuildFailure (
      runCommand "fail" { } ''
        echo ok-ish >$out
        echo failing though
        exit 3
      ''
    );
  }
  ''
    grep -F 'ok-ish' $failed/result
    grep -F 'failing though' $failed/testBuildFailure.log
    [[ 3 = $(cat $failed/testBuildFailure.exit) ]]
    touch $out
  ''
```

:::

## Related cairns

- [[nix-reference]]
