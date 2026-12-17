---
source: cairns/nixpkgs-man-build-helpers-testers-testequalcontents.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-testers-testequalcontents

> nixpkgs manual, build-helpers/testers.chapter.md: `testEqualContents` -- Check that two paths have the same contents.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/testers.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#tester-testEqualContents

## `testEqualContents` {#tester-testEqualContents}

Check that two paths have the same contents.

`assertion` (string)

: A message that is printed before the comparison, after `Checking:`.

`expected` (path or value coercible to store path)

: The path to the expected [file system object] content

`actual` (value coercible to store path) <!-- path value is possible, but wrong in practice, but let's not bother readers with our predictions -->

: The path to the actual file system object content to check

`postFailureMessage` (string)

: A message that is printed last if the file system object contents at the two paths don't match exactly.

`checkMetadata` (boolean)

: Whether to fail on metadata differences, such as permissions or ownership.
  Defaults to `true`.

:::{.example #ex-testEqualContents-toyexample}

## Related cairns

- [[nix-reference]]
