# GoKart CE v2.2 for the TI-84 Plus CE

By Mike Brunner (Titan_X) · December 13, 2026

Keep the little `ᵀ` between the walls for as long as you can. The road scrolls
automatically. The ambulance is still in service!

**[Download GoKart CE v2.2 with the player guide](https://github.com/TheTitanX/GoKart83/raw/refs/heads/ti84ce/release/gokartce.zip)** ·
[Calculator file only](https://github.com/TheTitanX/GoKart83/raw/refs/heads/ti84ce/ti84ce/build/GOKARTCE.8xp) ·
[TI-BASIC source](ti84ce/src/GOKARTCE.tibasic)

GoKart CE is a standalone TI-BASIC port of [GoKart v83.2](docs/readme.txt),
the November 2026 update for the original TI-83. This branch adds a fourth
class, **CE Turbo**, and keeps the scrolling road, traffic light, crash
animation, ambulance and score-dependent messages from the TI-83 game.

## Gameplay

| 150cc | CE Turbo |
| :---: | :---: |
| ![150cc race on the classic course reaching stage 2 with 1,040 points](ti84ce/media/GoKartCE-150cc.gif) | ![CE Turbo race on the wider course ending with the 28th anniversary message](ti84ce/media/GoKartCE-Turbo.gif) |

## Start a race

1. Extract `GOKARTCE.8xp` from the ZIP and transfer it to RAM with WebTILP.
   The game runs on stock TI-84 Plus CE firmware. No Python, shell or
   external libraries are required.
2. Press **PRGM**, choose **GOKARTCE** under **EXEC**, and press **ENTER**
   to run it. Press **ENTER** at the title screen and pick a class.
3. Steer with **←** and **→**. Press **2nd** to pause and **ENTER** to resume.
   Each scroll earns 10 points. A new stage starts every 1,000 points.
   After a crash, press **ENTER** on the results screen to finish.

Back up any existing `GOKARTCE` before replacing it. The game selects Full
and Classic modes and clears the variables it uses on normal exit. See
the [player guide](ti84ce/readme.txt) for the list.

## Choose your class

The 50cc, 100cc and 150cc timings were tuned to match GoKart v83.2 on
original TI-83 hardware as closely as possible. All three use a centered
16-column, 8-row playfield. Moving the kart up gives you more time to see
a curve coming.

| Class | What to expect | Wait per scroll |
| --- | --- | ---: |
| 50cc | The most warning before a turn | 180 ms |
| 100cc | A quicker road and one less row of warning | 120 ms |
| 150cc | The original 1998 challenge | 80 ms |
| CE Turbo | The fastest class, with room for turns across all 26 columns | 40 ms |

**CE Turbo** was designed to take full advantage of the TI-84 Plus CE's
faster CPU. It keeps the same four spaces between the walls as 150cc,
but the road can swing much farther across the screen. The waits above
are the programmed delays. Drawing the road and reading the keys also
take time.

## From Largo High School to the CE

Mike Brunner wrote GoKart in 1998 at Largo High School in Florida. Friends
traded games over link cables, and Mr. Napierala let Mike show his games
to the class on the overhead projector calculator.

On January 2, 2000, ticalc.org listed GoKart as [v83.0](archive/v83.0/README.md).
The README inside the ZIP says v83.1. The [separately recovered v83.1
program](archive/v83.1/README.md) is preserved alongside that original ZIP.
The [TI-86 adaptation](archive/ti86/README.md) survives in the archive too.

In November 2026, 28 years after writing the game, Mike revisited the
TI-83 code. [Version 83.2](CHANGELOG.md) added 50cc and 100cc alongside
the original 150cc race, unlocked the program and gave the results screen
a few new wisecracks. On December 1, 2026, it updated the
[original ticalc.org entry](https://www.ticalc.org/archives/files/fileinfo/107/10721.html).
GoKart CE v2.2 brings that update to the TI-84 Plus CE.

[Original README](docs/original-readme.txt) · [Recovered development history](docs/development-history.md) · [TI-83 gameplay recording](gokart83.gif)

## Calculator editions

| Calculator | Program | Source | Documentation |
| --- | --- | --- | --- |
| TI-84 Plus CE | [GOKARTCE.8xp](ti84ce/build/GOKARTCE.8xp) | [v2.2](ti84ce/src/GOKARTCE.tibasic) | [CE build and verification guide](ti84ce/README.md) |
| Original TI-83 | [GOKART.83p](GOKART.83p) | [v83.2](src/GOKART.tibasic) | [TI-83 player guide](docs/readme.txt) |
| Original TI-82 | [GOKART.82p](ti82/GOKART.82p) | [v2.1](ti82/GOKART.tibasic) | [TI-82 guide](ti82/README.md) |

The `ti84ce` branch maintains the CE edition. The [main branch](https://github.com/TheTitanX/GoKart83/tree/main)
contains the original TI-83 project and its build instructions.

Copyright (C) 1998-2026 TITAN / Mike Brunner. Please credit the original
author when porting or modifying the game.
