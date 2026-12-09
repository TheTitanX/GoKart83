# GoKart v83.2 for TI-83 Plus and MirageOS

[Download GOKARTM.8xp](GOKARTM.8xp) and transfer it to the TI-83 Plus with
WebTILP or another compatible link tool. Set the calculator to `FullScreen`
in `MODE` before playing.

1. Press `APPS` and open `MirageOS`.
2. Highlight `MAIN` and press `ENTER` to open the folder.
3. Highlight `GOKARTM` and press `ENTER` to launch it.
4. Press `ENTER` at the title screen and choose 50cc, 100cc, or 150cc.
   Steer with the arrow keys, pause with `2nd`, and resume with `ENTER`.

The file transfers as an editable TI-BASIC program in RAM. You can also
launch it from `PRGM` → `EXEC` → `GOKARTM`. The name `GOKARTM` lets this
edition coexist with a program named `GOKART`.

## Source and build

[GOKARTM.tibasic](GOKARTM.tibasic) adds an initial colon to the
[TI-83 v83.2 source](../src/GOKART.tibasic). The TI-BASIC editor displays it
as `::` at the start of the first line. MirageOS uses this token to identify
launchable TI-BASIC programs. The race logic, delays, and results are the
same as in v83.2.

Run these commands from the repository root with Python 3:

```sh
python tools/gokart83plus_codec.py build ti83plus/GOKARTM.tibasic ti83plus/GOKARTM.8xp
python tools/gokart83plus_codec.py verify ti83plus/GOKARTM.tibasic ti83plus/GOKARTM.8xp
```

[MirageOS program compatibility](https://detachedsolutions.com/mirageos/manual/programs.php)
