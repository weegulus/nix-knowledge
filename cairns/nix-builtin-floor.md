+++
name = "nix-builtin-floor"
description = "builtins.floor -- Rounds and converts *number* to the next lower NixInt value if possible, i.e."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-floor", "lib-floor", "lib-trivial-floor"]
related = ["nix-reference", "nix-lib-trivial-floor"]
status = "active"
verified = "2026-12-08"
+++

# builtins.floor

`builtins.floor number` -- function

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes |
| nix 2.36.0 | yes |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | yes |
| nixdram 2.36.0-4 | yes |
| nixsuper 2.35.0pre-b327961 | yes |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Rounds and converts *number* to the next lower NixInt value if possible, i.e. `floor *number* <= *number*` and
`*number* - floor *number* < 1`.

An evaluation error is thrown, if there exists no such NixInt value `floor *number*`.
Due to bugs in previous Nix versions an evaluation error might be thrown, if the datatype of *number* is
a NixInt and if `*number* < -9007199254740992` or `*number* > 9007199254740992`.

If the datatype of *number* is neither a NixInt (signed 64-bit integer) nor a NixFloat
(IEEE-754 double-precision floating-point number), an evaluation error will be thrown.

## doc (determinate 3.24.5-main.59ec5e4)

Rounds and converts *number* to the next lower NixInt value if possible, i.e. `floor *number* <= *number*` and
`*number* - floor *number* < 1`.

An evaluation error is thrown, if there exists no such NixInt value `floor *number*`.
Due to bugs in previous Nix versions an evaluation error might be thrown, if the datatype of *number* is
a NixInt and if `*number* < -9007199254740992` or `*number* > 9007199254740992`.

If the datatype of *number* is neither a NixInt (signed 64-bit integer) nor a NixFloat
(IEEE-754 double-precision floating-point number), an evaluation error is thrown.

## doc (lix 2.95.4)

Converts an IEEE-754 double-precision floating-point number (*double*) to
the next lower integer.

If the datatype is neither an integer nor a "float", an evaluation error will be
thrown.

## doc (lix 2.96.0)

Returns an integer value containing the largest integer less than or equal to *number* (which is either a float or integer).

If the result is out of range for the integer type, such as NaN, infinity, or a number with magnitude out of range, Lix throws an evaluation error.

Lix currently throws an evaluation error for some *integer* inputs between 2\*\*52 and 2\*\*63 - 1 as those previously experienced floating-point precision loss due to a Nix bug (https://github.com/NixOS/nix/issues/12899).
In a future release, such integers will be passed through.

## noogle

https://noogle.dev/f/builtins/floor/

aliases: `lib.floor`, `lib.trivial.floor`
