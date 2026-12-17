+++
name = "nix-multiline-string-quotes"
description = "Two single quotes '' inside a Nix ''...'' multiline string terminate the string and cause a parse error"
type = "feedback"
tags = []
related = []
status = "migrated"
verified = 2026-07-18
+++

Inside a Nix `''...''` multiline string, `''` is the closing delimiter. Any literal `''` in the content terminates the string and causes a parse error.

**Example that breaks:** embedding the text `--some-flag=''` (a flag with an explicitly empty quoted value) in the body of a `''...''` string. The `''` after the `=` ends the string right there, and everything after it is parsed as Nix.

**Fix for a flag that takes an empty value:** pass it with no quotes at all, `--some-flag=`. The bare `=` with nothing after it passes an empty string to the flag. No shell quoting needed.

**General fix:** To include literal `''` inside a `''...''` string, use `'''` (three single quotes). Usually, restructuring to avoid the need is cleaner.

**Origin:** a stray `--flag=''` in embedded config-file text causes a build-time parse error. This is a language rule affirmed on 2026-07-18, not something measured on a box.

Sibling trap, different mechanism: a nested `''` block interpolated into a `''` YAML heredoc dedents wrongly, see [[nix-yaml-indent-trap]].
