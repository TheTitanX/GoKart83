# GoKart v83.2 (TI-83)

A tiny scrolling racing game written in TI-BASIC by Mike Brunner (Titan_X).
Originally developed in 1998, archived on ticalc.org in January 2000, and
revisited in November 2026. The ambulance is still in service!

> **Status:** GoKart v83.2 was published on ticalc.org on December 1, 2026, updating the original January 2, 2000 archive entry.
>
> [Download from ticalc.org](https://www.ticalc.org/archives/files/fileinfo/107/10721.html) · [Download distribution ZIP from GitHub](release/gokart83.zip)

![GoKart gameplay](gokart83.gif)

## Calculator editions

| Calculator | Playable program | TI-BASIC source | Documentation |
| --- | --- | --- | --- |
| Original TI-83 | [GOKART.83p](GOKART.83p) | [GOKART.tibasic](src/GOKART.tibasic) | [Player guide](docs/readme.txt) |
| TI-83 Plus (MirageOS) | [GOKARTM.8xp](ti83plus/GOKARTM.8xp) | [GOKARTM.tibasic](ti83plus/GOKARTM.tibasic) | [Installation and build guide](ti83plus/README.md) |
| Original TI-82 | [GOKART.82p](ti82/GOKART.82p) | [GOKART.tibasic](ti82/GOKART.tibasic) | [Installation, gameplay, and build guide](ti82/README.md) |

The historical TI-86 fork is preserved in the archive. The Python utilities
under `tools/` build the calculator files on a computer.

## Play

Download [`GOKART.83p`](GOKART.83p) and transfer it to an original monochrome
TI-83 using compatible link software, or import it into Wabbitemu with your own
TI-83 ROM. Press `PRGM`, select `GOKART` from `EXEC`, and press `ENTER` to run.
The program is unlocked. Importing it replaces an existing program of the same name.

- Left/right arrows: steer between the road boundaries.
- `2nd`: pause; `ENTER`: resume.
- Earn 10 points per loop; advance a stage each 1,000 points.

| Class | Kart row | Additional delay per loop |
| --- | ---: | ---: |
| 50cc | 4 | 30 iterations |
| 100cc | 5 | 15 iterations |
| 150cc | 6 | None (classic gameplay) |

The game-over screen includes the score, stage, selected class and a score-based
message. See [player README](docs/readme.txt) and [changelog](CHANGELOG.md).

## Historical archive

- [v83.0 — original ticalc.org distribution and catalog record](archive/v83.0/README.md), including the unmodified 1,328-byte ZIP.
- [v83.1 — recovered historical program and documentation](archive/v83.1/README.md), preserved separately from the active release.

- [v86.1 — TI-86 historical fork](archive/ti86/README.md): inactive; preserved as-is, with no further releases planned.

## Development

The full recovered development sequence is represented by ten Git commits,
followed by a documentation/packaging commit. These are reconstructed snapshots,
not the original historical commit records. The archive listing calls the old
release v83.0; the recovered binary and its README display v83.1.

- `GOKART.83p`: current calculator binary (original TI-83 format).
- `src/GOKART.tibasic`: decoded, byte-round-trippable TI-BASIC source.
- `tools/gokart_codec.py`: Host-side Python 3 TI-BASIC binary codec (development only).
- `docs/original-readme.txt`: recovered original documentation, unmodified.
- `docs/development-history.md`: snapshot provenance and checksums.
- `docs/testing.md`: manual regression checklist.
- `release/gokart83.zip`: calculator distribution ZIP.

Verify the source/binary correspondence (standard-library Python only):

```sh
python tools/gokart_codec.py verify GOKART.83p src/GOKART.tibasic
```

After editing the source, rebuild to a separate file:

```sh
python tools/gokart_codec.py build GOKART.83p src/GOKART.tibasic build.83p
```

The codec retains the template's header, variable name and protection flag,
recalculates lengths and checksum, and only supports GoKart's known token subset.
Do not strip spaces or replace glyphs indiscriminately: text inside strings is
significant, and `ᵀ`, `⁻` and `b` encode specific TI tokens. Colons and newlines
retain the original separators. See the [TI-83 token reference](https://debrouxl.github.io/tilp-linkguide/ti83/tokens.html).

## Compatibility and status

The original and first difficulty build were reported working in Wabbitemu.
The recovered files have valid checksums and byte-exact source round trips.
The final snapshot has not been independently executed in this environment.
The TI-83 Plus has a separate MirageOS-compatible `.8xp` edition. The original
`.83p` release is for the TI-83. CE/Evo ports are outside this repository.
The TI-86 version is an inactive historical fork, archived separately.
No calculator ROMs are distributed.

Current ticalc.org listing (original archive entry, updated to v83.2): [ticalc.org, file 10721](https://www.ticalc.org/archives/files/fileinfo/107/10721.html).

Copyright (C) 1998-2026 TITAN / Mike Brunner. No new software license has
been assigned; licensing terms remain for the author to decide.
