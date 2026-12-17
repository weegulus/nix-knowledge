+++
name = "nix-pkgs-fetchfromsourcehut"
description = "pkgs.fetchFromSourcehut -- fetchFromSourcehut pkgs.fetchFromSourcehut Functor Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-fetchfromsourcehut"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.fetchFromSourcehut

source: https://noogle.dev/f/pkgs/fetchFromSourcehut/ (fetched 2026-12-08T04:02:50Z, noogle's nixpkgs master, not the pin this reference was generated from)

### fetchFromSourcehut

## pkgs.fetchFromSourcehut

Functor

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

This is a Functor

Learn about functors

### Implementation

The following is the current implementation of this function.

```
{
    owner,
    repo,
    rev ? null,
    tag ? null,
    name ? repoRevToNameMaybe repo (lib.revOrTag rev tag) "sourcehut",
    domain ? "sr.ht",
    vc ? "git",
    fetchSubmodules ? false,
    ... # For hash agility
  }@args:

  assert (
    lib.xor (tag == null) (rev == null)
    || throw "fetchFromSourcehut requires one of either `rev` or `tag` to be provided (not both)."
  );

  assert (
    assertOneOf "vc" vc [
      "hg"
      "git"
    ]
  );

  let
    urlFor = resource: "https://${resource}.${domain}/${owner}/${repo}";
    rev' = if tag != null then tag else rev;
    baseUrl = urlFor vc;
    baseArgs = {
      inherit name;
    }
    // removeAttrs args [
      "owner"
      "repo"
      "rev"
      "tag"
      "domain"
      "vc"
      "name"
      "fetchSubmodules"
    ];
    vcArgs = baseArgs // {
      rev = rev';
      url = baseUrl;
    };
    fetcher = if fetchSubmodules then vc else "zip";
    cases = {
      git = {
        fetch = fetchgit;
        arguments = vcArgs // {
          fetchSubmodules = true;
        };
      };
      hg = {
        fetch = fetchhg;
        arguments = vcArgs // {
          fetchSubrepos = true;
        };
      };
      zip = {
        fetch = fetchzip;
        arguments = baseArgs // {
          url = "${baseUrl}/archive/${rev'}.tar.gz";
          postFetch = optionalString (vc == "hg") ''
            rm -f "$out/.hg_archival.txt"
          ''; # impure file; see #12002
          passthru = (args.passthru or { }) // {
            gitRepoUrl = urlFor "git";
          };
        };
      };
    };
  in
  cases.${fetcher}.fetch cases.${fetcher}.arguments
  // {
    inherit tag;
    rev = rev';
    meta.homepage = "${baseUrl}";
  }

```
