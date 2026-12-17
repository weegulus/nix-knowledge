+++
name = "vulnix-scan"
description = "How to CVE-scan a running NixOS system with vulnix without being fooled: scan the runtime closure, NVD coverage is six years, structuredAttrs patches are invisible, CPE matching ignores vendors, extra nixpkgs in the closure and renamed forks."
type = "reference"
tags = ["vulnix", "cve", "security", "nvd", "structuredattrs", "whitelist", "fetchpatch2"]
related = []
status = "migrated"
verified = 2026-11-11
+++

Measured 2026-11-11 with vulnix 1.12.5 from a pinned nixpkgs, read from its source (`nvd.py`, `derivation.py`, `whitelist.py`). Each behaviour below was confirmed from that source or by running the tool.

## Running it

Build vulnix, then scan the running system's runtime closure:

`vulnix -C /run/current-system -w whitelist.toml --json > scan.json`

- `-C` scans the runtime closure. `-S` walks build-time requisites and is much noisier.
- Exit code 2 means unwhitelisted matches were found. It is not an error.
- The cache lives in `~/.cache/vulnix`. NVD timed out on its 2021 feed (`read timeout=10`) while curl and vulnix's own python fetched it in 0.4s; a plain retry worked.
- A whitelist wants one `["pname-version"]` section per name, with keys `cve`, `comment` and `until` (YYYY-MM-DD), per `whitelist.py`. Generating it from the scan output plus the triage notes avoids retyping CVE ids.

## How vulnix misleads (all confirmed from its source or by running it)

- **Six years of NVD only.** `nvd.py:41` is `range(current - 5, current + 1)`.
- **Blind to structuredAttrs patches.** `derivation.py:103` reads `envVars.get("patches")`, but in structuredAttrs derivations the patches live under `.structuredAttrs.patches`. libssh2 (10/10) and unzip (3/3) were flagged although every CVE had a CVE-named patch. Check with `nix derivation show <drv> | jq '.derivations[].structuredAttrs.patches'`.
- **CPE product name only, vendor ignored.** "cargo" matched the MediaWiki Cargo extension, "git" the Jenkins Git Plugin, "snappy" a PHP library, "orc" Apache ORC, "malcontent" chainguard's scanner, "zlib" Cloudflare's fork and the Ruby gem. Read NVD's description before believing a hit.
- **Naive version ranges.** "before 5.42.3-RC1" flags 5.42.3. A date-style "git-master before 2025-01-13" flags every ffmpeg. "through X" flags releases that already carry the fix.
- **Wrapper derivations.** `dbus-1.drv` (an /etc config directory) and `lapack-3.drv` (a wrapper) are read as versions "1" and "3".
- **Renamed forks are never scanned.** A fork packaged under a vendor-prefixed name, such as `myfork-ffmpeg-8.1.3-2`, matches no CPE yet may be the very component that parses untrusted input, so it has to be mapped to the upstream project's CVEs by hand.

## The closure can hold more than one nixpkgs

A runtime closure can mix the main nixpkgs pin and a flake input's own older nixpkgs (an input that does not follow the main one). A serious hit can come only from that second set. For each flagged derivation, run `nix why-depends /run/current-system <out>` before deciding where the fix belongs, and where possible make the extra input follow the main nixpkgs again.

## Fixing a hit with a local override

- Backport upstream fixes with `fetchpatch2`. A patch can span several commits where the last calls an API an earlier one adds, so take all of them; hunks that do not apply on the older release (for example `doc/APIchanges` or a `version.h`) are dropped with fetchpatch2 `excludes`.
- A code forge's generated `.patch` output can drift under a fixed hash (nixpkgs#583143 hit it, and all five hashes in nixpkgs#575362 failed), so prefer GitHub mirror URLs.
- Prove the fix landed in the artifact, not only in the expression: fix-only strings (for ffmpeg, "possible man-in-the-middle attack, refusing" and "Too many RTSP redirects") are present in the new libavformat and absent from the old one.
- When disabling a build feature removes a vulnerable dependency, check the option still exists after updates: a meson option can be removed upstream (`Unknown option`) and break the build. Re-scan to confirm the dependency is gone from the runtime closure.
- Re-run after the next nixpkgs bump to see which items were fixed upstream. Use `until` dates on whitelist entries so they expire on purpose.
