---
source: cairns/nix-shop-ci-restock.md
tags: [nix-shop, ci, github-actions, restock, schedule]
type: project
status: migrated
verified: 2026-10-30
---

> How nix-shop's revision index is refreshed by a scheduled GitHub Actions workflow, with the traps found, the measured scheduling delay and what remained unproven.

# nix-shop index refresh in CI

nix-shop's index (`index/revisions.json`, `versions.json`, `paired-rev`) is refreshed by a GitHub Actions workflow, `.github/workflows/restock.yml`, without anyone running `restock` by hand. Consumers who pin nix-shop as a flake input bump the pin to pick up a refreshed index. The workflow was built and proven 2026-10-30 and covers the unstable index only. Tool overview: [[nix-shop]]; the manual command and its traps: [[restock-repo-trap]]; how the index is built: [[shop-index-generation]].

## Design decisions

- The workflow commits the refreshed index straight to `main`; no pull requests.
- `paired-rev` follows the latest `flake.lock` of nix-index-database.
- The trigger is a cron schedule, so GitHub's 60-day auto-disable of workflows on inactive public repos is avoided. The index moves at about 0.7 nixpkgs bumps per day, so one run per day is enough.
- No Nix version pinning: the project has to work on any nix-capable machine.
- Stable AND unstable indexes were both intended to ship. The stable one is NOT built; this workflow is unstable only.
- The README states no inventory numbers, because they go stale on every restock.

## Shape of the workflow

- Triggers: `schedule` and `workflow_dispatch` (boolean input `dry_run`). There are no pull_request triggers, so no fork can reach secrets.
- `restock` job: `contents: write`, guarded by `github.ref == 'refs/heads/main'` so a dispatch from another branch cannot push its tree onto main. It makes a treeless bare clone of nixpkgs and runs `nix run .#restock -- --clone ... --pin nixos-unstable --nix-index-lock <downloaded flake.lock> --threads $(nproc)`, then a completeness check, then a step that writes the commit message, then commit and push with a 3x rebase-retry.
- Concurrency group `restock`, `cancel-in-progress: false`.

## Traps found by running it

- `--pin nixos-unstable` is not optional. Without it restock reads the repo's OWN `flake.lock` and appends nothing, see [[restock-repo-trap]].
- restock exits 0 on a partial index. `index.py --incremental` stops at a revision with no extraction, or counts a failure, and still exits 0. The workflow therefore checks that `versions.json` `revisionCount` equals `len(revisions.json)` and that no revision lacks `narHash`. The check was tested to fail when the count is short by one.
- Stable silently no-opped before 2026-10-30. `revisions.nu` listed only the `nixos/unstable/` bucket prefix plus release tags and used `--pin` only as a date cutoff, so `restock --pin <stable head>` added +0. The pinned rev is now appended as its own row (`channel: "pin"`); only the pin is added, not intermediate stable bumps.
- A treeless clone is enough: `git clone --bare --filter=tree:0` of nixpkgs is about 0.6 GB and 24 s on the runner, against about 3.2 GB for a full bare clone. restock fetches the trees it needs.
- The default `GITHUB_TOKEN` is read-only when the repo sets `default_workflow_permissions: read`, so the job sets `permissions: contents: write` itself.
- `.per-rev` is gitignored and absent on the runner. That is fine: incremental mode only extracts revisions at offset >= `revisionCount`.

## Proven 2026-10-30

- A dry run took about 88 s and produced restock output identical to a local rehearsal (31,863 attrs, 307,806 pairs), on Nix 2.35.4 on the runner.
- A real run took 1m42s for the `restock` job and produced a commit touching only the three index files, pushed as a fast-forward.
- Consumer end: a lock update of the flake input changed only the nix-shop lock entry (rev, narHash, lastModified). The tool's narHash equalled `nix flake prefetch`'s; the submodule narHash bug in [[tack-inputs]] does not apply because nix-shop has no submodules.

## Scheduled runs, measured

- GitHub's `schedule` trigger does fire; it was late, not dropped. The first scheduled run (`event=schedule`) was created about 5h39m after its cron slot. The jobs passed (restock 1m39s) and the commit added +1 revision. That run also shows `!inputs.dry_run` is truthy on a schedule trigger, since the commit step ran.
- As of 2026-11-03 (`gh run list --workflow restock.yml`, all `event=schedule`, all green), n=3: the runs were created 5h39m, 6h35m and 8h15m after their slots, each later than the last by about an hour. Three points are not a trend, but the delay is not stable. An `ubuntu-latest` hourly-crowding explanation was never checked.

## Not proven

- Whether bot commits count as repository activity for the 60-day inactivity clock.
- GitHub annotated the run: "ubuntu-latest will migrate to Ubuntu 26 beginning October 19, 2026". Which image the run used was not checked; git and Python versions could move.
- The stable index is not designed beyond: unstable history up to branch-off plus the stable-line bumps, a second index dir, a matrix entry, and a per-release bucket prefix bump every six months or so. Exact pairing is structurally impossible for stable because nix-index-database builds from unstable. The bucket has `nixos/26.05/`, `nixos/25.11/` and `-small` variants.

## Repository

- https://github.com/weegs710/nix-shop

## Related cairns

- [[nix-shop]]
- [[shop-index-generation]]
- [[restock-repo-trap]]
- [[tack-inputs]]
- [[nix-run-is-not-tied-to-nixpkgs]]
