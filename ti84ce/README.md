# GoKart CE v2.2 · TI-84 Plus CE

By Mike Brunner (Titan_X)
Copyright (C) 1998-2026 TITAN

GoKart CE ports [GoKart v83.2 for the TI-83](../src/GOKART.tibasic) to
stock TI-84 Plus CE firmware. The calculator runs the editable TI-BASIC
program on its own. Python is used only on the computer to build and test it.

[Download the game](../release/gokartce.zip) · [Installation and controls](readme.txt) · [History](../README.md#from-largo-high-school-to-the-ce) · [Changes](CHANGELOG.md) · [Test record](TESTING.md)

## Gameplay

| 150cc | CE Turbo |
| :---: | :---: |
| ![150cc race on the classic course reaching stage 2 with 1,040 points](media/GoKartCE-150cc.gif) | ![CE Turbo race on the wider course ending with the 28th anniversary message](media/GoKartCE-Turbo.gif) |

## Display and timing

| Class | CE home-screen row | Row in the classic field | Programmed wait |
| --- | ---: | ---: | ---: |
| 50cc | 5 | 4 | 180 ms |
| 100cc | 6 | 5 | 120 ms |
| 150cc | 7 | 6 | 80 ms |
| CE Turbo | 7 | 6 | 40 ms |

The three classic classes use rows 2–9 and columns 6–21. Their delays
approximate the pace of v83.2 on original TI-83 hardware. CE Turbo takes
advantage of the faster CE CPU with the shortest wait and a 26-column
course. Actual time per scroll includes drawing and key handling.

All classes scroll with `Disp` and draw with `Output(`. The game uses
home-screen text throughout and leaves graph drawings alone. The three
classic loops clear the outgoing top line to keep the field centered.
Each class clears its incoming row after scrolling so that the stage
divider appears only once. The score, stage and class start at column 6.
Turbo's anniversary line spans columns 4–23.

Use [build/GOKARTCE.8xp](build/GOKARTCE.8xp) for normal play. The
[alternate build](compat/GOKARTCE.8xp) places the field on rows 1–8
for troubleshooting row 9 errors. It has the same program name and
replaces the main build if transferred. Only the main build ships in the ZIP.

## Maintaining the game

`src/GOKARTCE.tibasic` is the editable source. The menu sets K to 1, 2, 3 or 4. All classes enter the countdown at GO. A, B, C and T are the race labels for 50cc through Turbo in order. The four loops keep fixed row numbers, delays and collision history depths. They share the crash and ambulance code at CR. All jumps are outside loops and multi-line conditionals.

| Variable | During the race | After impact |
| --- | --- | --- |
| A | Kart screen column | Impact column |
| B | Incoming left wall | First ambulance column |
| C, D, E, I, J | Previous wall columns, newest first | No longer needed |
| F, G | Score and stage | Results |
| H | Last key | Impact row |
| K | Class | Result selection |
| X | Random turn | Ambulance position |

The classic left wall ranges from 7 to 15 and Turbo from 3 to 19. The right wall is five columns farther right. 50cc checks J, 100cc checks I and the faster classes check E. Each iteration adds 10 to F. Starting from F=G=0, the next divider is due when F equals 1000 times G at the start of a live frame. A crash exactly at 1,000 therefore still shows stage 1.

## Build and verify

Run from the root of the `ti84ce` branch with Python 3.9 or newer.
The scripts use the standard library and the repository's unchanged
[TI-83 codec](../tools/gokart_codec.py).

```sh
python3 ti84ce/tools/ce.py verify
python3 ti84ce/tools/check.py
```

Edit [src/GOKARTCE.tibasic](src/GOKARTCE.tibasic) in UTF-8. Preserve the
spaces in quoted strings and the exact glyphs for the kart (`ᵀ`), negative
sign (`⁻`), ambulance (`b`) and vertical line (`|`). The codec supports
the token subset used by GoKart. See the [TI-Toolkit token table](https://github.com/TI-Toolkit/tokens/blob/main/8X.xml).

```sh
python3 ti84ce/tools/ce.py build
python3 ti84ce/tools/compat.py
python3 ti84ce/tools/check.py
python3 ti84ce/tools/package.py
```

The packaging script generates [release/gokartce.zip](../release/gokartce.zip)
with the program and player guide, plus [SHA256SUMS.txt](SHA256SUMS.txt)
for verification from the repository root.
