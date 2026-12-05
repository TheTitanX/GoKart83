# GoKart v2.1 for the TI-82

[Download GOKART.82p](GOKART.82p) for the original monochrome TI-82.
GoKart v2.1 is a standalone TI-BASIC port of GoKart v83.2 by Mike Brunner
(TITAN). It includes all three classes, the traffic-light countdown, the
crash and ambulance sequence, and the score, stage and class results.

Transfer the file with TI-82-compatible link software. On the calculator,
press **PRGM**, select **GOKART** from **EXEC**, then press **ENTER** to run it.
Press **ENTER** again at the title screen to open the class menu. Use the
left and right arrows to steer. Press **2nd** to pause and **ENTER** to resume.
Each racing iteration earns 10 points. The stage advances every 1,000 points.

The calculator program is editable. Back up an existing program named
`GOKART` before replacing it. The game uses the full home screen and writes
scratch variables `A` through `K`, `X` and `Y`.

## TI-82 compatibility

The original TI-82 uses the `fPart` and `int` tokens without an attached
opening parenthesis. The stage check is `fPart (F/1000)=0`, with the
opening parenthesis entered separately. The road uses `int (3*rand)-1`
to choose a step of −1, 0 or 1. The port leaves its scratch variables in
memory because the original TI-82 has no `DelVar` command. The kart uses
the original superscript `ᵀ` (matrix transpose) glyph. The ambulance
uses the original `[+b` sprite. Steering into either wall triggers a crash
against the current road row before the next scroll.

The binary has been checked against the TI-82 link file format and run
in TilEm with TI-82 ROM 19.0.

## Build and verify

Run from the repository root with Python 3.9 or newer.

```sh
python tools/gokart82_codec.py build ti82/GOKART.tibasic ti82/GOKART.82p
python tools/gokart82_codec.py verify ti82/GOKART.tibasic ti82/GOKART.82p
```

See the [TI-82 token table](https://merthsoft.com/linkguide/ti82/tokens.html)
and [link file format](https://merthsoft.com/linkguide/ti82/fformat.html).
