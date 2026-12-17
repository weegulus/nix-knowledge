---
source: cairns/empty-grep-is-not-absence.md
tags: [epistemics, grep, nixos, etc, symlink, verification]
type: feedback
status: migrated
verified: 2026-08-27
---

# empty-grep-is-not-absence

> An empty search result is evidence about the SEARCH, not the world. grep -r skips symlinks and on NixOS /etc is almost entirely symlinks into the store; rg skips hidden directories; a wrapper's exit code belongs to its last command; a control that does not reproduce the real conditions proves nothing; an absence has a timestamp.

**`grep -r` does not follow symlinks encountered during directory recursion. `grep -R` does.**

On NixOS this is a landmine, because `/etc` is built almost entirely out of symlinks into `/etc/static/...` and from there into `/nix/store`. So `grep -r <anything> /etc/<dir>/` reliably returns **nothing at all** while the answer sits right there.

Example: `grep -rn '<service>' /etc/tmpfiles.d/` prints nothing, while `grep -Rn '<service>' /etc/tmpfiles.d/` shows the tmpfiles rules in `00-nixos.conf`. Concluding "no tmpfiles rule declares this directory" from the first command would be flat wrong.

## The actual lesson

Not "remember -R". That is the shallow fix.

**An empty result is a fact about the search, not about the world.** Absence is a positive claim and it needs its own evidence, the same standard as any other load-bearing claim. A search that finds nothing has two readings and they are NOT equally likely just because one is convenient:

1. the thing is not there
2. the search could not have found it

Reading 2 deserves the suspicion, because a search returning zero is exactly what a broken search looks like. A directory with dozens of conf files that matches zero times for a service that demonstrably has directories being managed should produce confusion, and noticing confusion is the job.

## How to apply

Before reporting absence, prove the search was capable of finding a positive:

- run it against something KNOWN to be present; if that also comes back empty, the search is broken
- `ls -la` the directory first; symlinks are visible instantly and change which flags are needed
- prefer a positive query over a negative one: `ls` and read, rather than `grep` and conclude
- say "not found with X" instead of "it does not exist"; the first is what is actually known

Never write an unproven absence into notes. A wrong presence claim gets caught the moment someone looks; a wrong absence claim just sits there redirecting every future investigation.

## The inverse: a FULL file that is still absence

Same failure wearing a different hat: a log that is large and growing can still say nothing about the component being debugged, if that component's logger is off and something else keeps writing to the file. "Not in the log" feels proven because the file is fat. Check WHO is writing before concluding anything from what a file does or does not contain.

## Same shape with find

A `find` over two chosen roots at `-maxdepth 6` is a claim about those directories, not about the world. It also misses a file that is shadowed: if a zero-byte file is bind-mounted over a path, the real bytes are hidden and the only name that exists is the empty one.

Two separate errors, and the second is the worse one:

1. **The search scope was chosen, and the answer was about the scope.**
2. **An absence in the filesystem was turned into a claim about history.** "It is not on disk" and "it never existed" are different statements needing different evidence. The evidence for the second lives in the record of what happened (a session log, shell history, a download log).

**The rule extension: never infer past events from present filesystem state.** If the claim is about what happened, read the record of what happened.

## The needle that catches a broken search

Searching a binary for a feature can return zero hits, and zero is sometimes a *believable* answer, because the program plausibly does not implement the feature. Nothing about the result feels wrong. What breaks it is the first bullet of "How to apply": run the search against something known to be there, such as a string the program demonstrably uses. If that needle also returns zero, the search is broken.

A common cause on NixOS: `bin/<name>` is a ~20 KB makeCWrapper shim, not the program. The real binary is `bin/.<name>-wrapped`. See [[nix-wrapped-binary-inspection]].

**The generalisation: the needle matters most when the empty result is plausible.** A zero that looks wrong prompts a second look on its own. A zero that looks right is the one that gets written down as a finding, and the needle is the only thing standing in front of it.

## An absence has a timestamp

A check can correctly show that a path does not exist, and the path can come into existence afterwards (an application is run, a service starts, a build finishes). Asserting "it still does not exist" later, from the earlier observation, is wrong although the original check was right.

**An observation has a timestamp**, and the most predictable invalidation is someone acting on earlier advice in between.

The trigger for a fresh read is the moment of ASSERTION, not the passage of time. Do not poll; check once, immediately before the claim is made. The older the observation, the more this applies. The tell: a summary of what changed that sources one line of it from before the change happened.

## A control that does not reproduce the conditions is not a control

The worst variant, because a control IS run and it still misleads.

Take a sweep of a large port range that reports no open ports for a service, with a single `nc -z -w2 <host> <port>` against a known-open port as the control. The control succeeds, and the empty sweep is taken as a real negative, even though a direct probe of the port the service actually uses would show it open.

**The control shared almost nothing with the thing it was controlling.** One connection versus tens of thousands. A long timeout versus a short one. Sequential versus highly parallel. All it established was that a single relaxed probe works, which was never in doubt. It could not have detected the failure mode, so its success carried no information. A heavily parallel sweep can miss ports that are open serially, non-deterministically from run to run.

**The test:** could this control have come out negative if the thing under suspicion were happening? If not, it is a placebo. A control has to reproduce the load, the concurrency, the timeout and the volume of the real attempt, or it is just a second, easier question that happened to be answered.

This is the sharpest form of the whole rule. An empty result is a fact about the search, and "the search works" is itself a search, with its own way of being empty for the wrong reason.

## Four more checks that say nothing

Each is caught only because a result contradicts something else already known.

1. **`rg` skips hidden directories.** `rg -n -i <name> .` returns nothing for a reference that lives in a dot directory such as `.github`, so "nothing declares it" can be the reverse of the truth. `rg --hidden` finds it. This is `grep -r` and symlinks again in a new coat.
2. **A garbled `ls` reads as a positive.** `ls -la <dir> | awk '{print $1,$NF}'` on a missing directory prints `ls: directory`, which looks like the directory exists; it is `ls: cannot access ...: No such file or directory` mangled by `awk`. Absence in a pipeline can look like presence: read the raw `ls` before reshaping it.
3. **A cache is a search that never touched the target.** pip's HTTP cache serves the first response for every later run, so environment variables that should change the result "do nothing" because the test never reaches the network. Use `--no-cache-dir` and a positive control.
4. **A wrapper's exit code belongs to its last command.** A line that ends in `| tail` reports the exit status of `tail`, so a failed build reads as "exit 0". Write `exit=$?` into the log and read the log.

The common test is the one above: could this check have come out the other way? None of these four could have.

## The dotted path does not see a binding

When auditing which modules read a given option `foo.bar`, a search for the literal string `foo\.bar` can return ONE reader while another module reads it through `inherit (osConfig.foo) bar;` and then uses `bar.something`, so the string `foo.bar` never occurs there. Likewise grepping `${user}` misses a bare `User = user;` in a systemd unit.

For "who reads option X" the dotted path is a lower bound. Also search the leaf name (`\bbar\b` near `osConfig` or `config`), `inherit (...)` forms and `with config.foo`, or evaluate the thing that would break: remove the option's value and see which modules fail to evaluate. Eval is the search that cannot miss a binding.

## Related cairns

- [[nix-wrapped-binary-inspection]]
