# GoKart v2.1 for the TI-82

[Download GOKART.82p](GOKART.82p) for the original monochrome TI-82.
GoKart v2.1 is a standalone TI-BASIC port of GoKart v83.2 by Mike Brunner
(TITAN). It includes all three classes, the traffic-light countdown, the
crash and ambulance sequence, and the score, stage and class results.

![GoKart v2.1 in Wabbitemu, from the 150cc countdown through the crash, ambulance and 840-point finish](gokart82.gif)

Transfer the file with TI-82-compatible link software. On the calculator,
select **FullScreen** in **MODE**. Press **PRGM**, select **GOKART** from
**EXEC**, then press **ENTER** to run it.
Press **ENTER** again at the title screen to open the class menu. Use the
left and right arrows to steer. Press **2nd** to pause and **ENTER** to resume.
Each racing iteration earns 10 points. The stage advances every 1,000 points.

The calculator program is editable. Back up an existing program named
`GOKART` before replacing it. The game uses the full home screen and writes
scratch variables `A` through `K`, `X` and `Y`.

## Program and source

| Path | Purpose |
| --- | --- |
| [GOKART.82p](GOKART.82p) | Editable calculator program ready to transfer |
| [GOKART.tibasic](GOKART.tibasic) | Plain-text TI-BASIC source for the TI-82 |
| [gokart82_codec.py](../tools/gokart82_codec.py) | Builds the TI-82 program file and verifies it against the source |
| [TI-83 GOKART.tibasic](../src/GOKART.tibasic) | Companion TI-BASIC source for the original TI-83 |

The source starts with the title and class menu. Labels `1`, `2`, and `3`
select 50cc, 100cc, and 150cc respectively. Each class has its own race,
crash, and ambulance sequence and branches to the shared results at label `4`.

| Class | Kart row | Extra delay per loop |
| --- | ---: | ---: |
| 50cc | 4 | 30 iterations |
| 100cc | 5 | 15 iterations |
| 150cc | 6 | 0 iterations |

`A` is the kart column. `B` is the left edge of the next road row.
`C`, `D`, `E`, `I`, and `J` hold road positions from earlier rows.
The right wall is five columns from the left wall. `F` and `G` hold the
score and stage, and `H` holds the latest key code.

## TI-82 compatibility

The TI-82 source follows the TI-83 v83.2 statement order, including where
the race loop checks for a wall collision. The kart can briefly appear over
a wall between steering and the next loop check. Both editions use the
superscript `ᵀ` for the kart and `[+b` for the ambulance.

| TI-83 source | TI-82 equivalent |
| --- | --- |
| `fPart(F/1000)` | `fPart (F/1000)`, with a separate opening parenthesis |
| `randInt(⁻1,1` | `int (3*rand)-1`, which also chooses −1, 0, or 1 |
| `DelVar` scratch cleanup | Scratch variables stay in memory because the TI-82 lacks `DelVar` |
| `GOKART-V83.2` | `GOKART V2.1` on the results screen |

The TI-82 listing uses one statement per line and explicitly closes the
parentheses that the TI-83 listing omits at statement boundaries.
The binary was transferred and run in TilEm with TI-82 ROM 19.0.

## Build and verify

Run from the repository root with Python 3.9 or newer.

```sh
python tools/gokart82_codec.py build ti82/GOKART.tibasic ti82/GOKART.82p
python tools/gokart82_codec.py verify ti82/GOKART.tibasic ti82/GOKART.82p
```

See the [TI-82 token table](https://merthsoft.com/linkguide/ti82/tokens.html)
and [link file format](https://merthsoft.com/linkguide/ti82/fformat.html).
