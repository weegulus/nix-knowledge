---
source: cairns/version-attr-is-not-the-rev.md
tags: [nixpkgs, flake, tack, version, pin, rev, epistemics, gh-api]
type: reference
status: migrated
verified: 2026-08-31
---

# version-attr-is-not-the-rev

> pkgs.<x>.version matching your flake pin's version does not mean they are the same code. nixpkgs packages a tag; a pin on the default branch can be many commits ahead with the same version string. Diff the revs, not the version attrs.

Measured 2026-08-31 with tack (manic-systems/tack). `pkgs/by-name/ta/tack/package.nix` in the pinned nixpkgs does `fetchFromGitHub` of a tag `v${version}`. The tag v1.0.1 was resolved to `779c0d56` via `gh api`. `gh api compare` against a flake pin at `62a67545` gave ahead by 5. `src/cli.rs` fetched at the tag rev was grepped: zero hits for `exclude`, against 5 hits in the pinned build.

Both of these report `1.0.1`. They are not the same program.

A flake pin at `62a67545adaf01b48d01ee73c0d16353ca68432e` and `pkgs.tack`, which builds `v1.0.1`, i.e. `779c0d56500d702f23d5b0e015b3d6f3a06d4614`, both evaluate `version` to `"1.0.1"`. The out paths differ, which is a hint, but a differing out path proves nothing on its own: following a different nixpkgs is enough to change it.

The real check is `gh api .../compare/<tag-rev>...<pin-rev>`:

```
status:   ahead
ahead_by: 5

cli: fix version reporting
.tack: use concatMap and listToAttrs instead of merging
.tack: move some constant info outside of the call scope
.tack: move variable to lower scope
update: add --exclude argument
```

So the pin has `tack update --exclude` and `pkgs.tack` does not. Both ends were confirmed rather than inferred: `src/cli.rs` at the pin has `exclude` at lines 20, 76, 78, 207, 212; the same file fetched at `779c0d56` (244 lines, real content, `Update` variant present at :19/:71/:164) has zero occurrences.

The consequence: a build of `pkgs.tack` lacks `--exclude`, so getting it needs a `fetchpatch` of upstream `manic-systems/tack` PR 86 on top of the tag. On the flake pin that patch is redundant. Whether such a patch is needed depends entirely on which build is in use, so judge each build by its own rev.

## Why this happens

`pkgs/by-name/ta/tack/package.nix` does:

```nix
version = "1.0.1";
src = fetchFromGitHub {
  owner = "manic-systems"; repo = "tack";
  tag = "v${finalAttrs.version}";
  ...
};
```

Packaging a tag is normal and correct nixpkgs practice. A tack pin like `url = "gh:manic-systems/tack"` with no ref tracks the default branch, so it drifts ahead of the last tag the moment upstream lands anything. Upstream also does not bump `version` between tags, so the version attr keeps saying 1.0.1 for every commit after the tag.

## The check

Before swapping a flake/tack pin for `pkgs.<x>` (or the reverse), do not compare version strings. Do this:

1. Read the package's `src` in nixpkgs to find what it actually fetches (tag, rev or branch).
2. Resolve that to a rev: `gh api repos/<o>/<r>/git/ref/tags/<tag> --jq '.object.sha'`
3. `gh api repos/<o>/<r>/compare/<that>...<your pin rev>` and read `status` and `ahead_by`.
4. If it is ahead, read the commit subjects and decide whether you are losing anything you use.

Step 4 is the one that matters. "5 commits ahead" is meaningless until you see that one of them is the flag you depend on.

## Second-order: the vendored resolver

Three of those five commits are `.tack:` resolver changes. The vendored `.tack/default.nix` header says:

```
# tack-managed resolver. delete this line to take ownership; tack will leave it alone afterwards.
```

So downgrading the tack binary and then running `tack update` could rewrite the resolver backward. The header is verbatim from a live file; that it would actually rewrite on a downgrade is inference, not something tested. If you move to the older build, check the resolver diff.

See [[nixpkgs-ships-the-module]] for the related trap in the same swap: the module may already be loaded from module-list.nix, so the answer is usually to keep your pin and just override `package`.

## Related cairns

- [[nixpkgs-ships-the-module]]
- [[tack-github-token]]
- [[tack-inputs]]
- [[nix-release-traps]]
