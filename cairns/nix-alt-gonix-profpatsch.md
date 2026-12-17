+++
name = "nix-alt-gonix-profpatsch"
description = "gonix (Profpatsch) -- lang-only (+ sandbox), last commit 200: LLM-assisted \"naive translation of the nix parser and evaluator to pure go\". Hash-perfect `.drv` for the author's system. About 2x CppNix eval time. U"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "lang-only-sandbox"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# gonix (Profpatsch)

class: lang-only (+ sandbox) | report status: archived on Codeberg, moved | runnable CLI: not stated | in nixpkgs: no

live repo status, read 2026-12-08T04:00:49Z via http get: `{"how": "http get", "http": 200}`

## discovery report entry

- **URLs:** https://sources.profpatsch.de/gonix/ (HTTP 200), old https://codeberg.org/Profpatsch/gonix (Codeberg API: `archived=true`, "MOVED TO https://sources.profpatsch.de/gonix/"), Discourse https://discourse.nixos.org/t/gonix-i-translated-the-nix-parser-evaluator-to-pure-golang/78313
- **Language / license:** Go. "unchanged from Lix" per post, exact license not named.
- **Status:** last Codeberg commit 2026-05-31 "feat(gonix): implement seccomp BPF syscall filtering". The new host has no API I could read.
- **What:** LLM-assisted "naive translation of the nix parser and evaluator to pure go". Hash-perfect `.drv` for the author's system. About 2x CppNix eval time. Uses the Nix daemon for IFD (post).
