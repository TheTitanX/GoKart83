# GoKart CE v2.2 verification

## Hardware and build provenance

Development hardware was a non-Python TI-84 Plus CE, revision AF, running
OS 5.8.4.0058. Mike tested the CE edition with WebTILP and selected the
monochrome gameplay. He approved v2.1 RC1 for release as v2.2. The final
version-number build was verified on the computer. It has no separate
physical test result.

The main program's 2,535-byte token stream differs from RC1 at one
zero-based offset, 2155. The version digit on the results screen changed
from 1 to 2. The transfer header comment and checksum also changed.
The 2,611-byte file has TI checksum `FA30`.

## Automated checks

- Confirm that the v83.2 program, source and codec match the repository's Git blobs. Rebuild the original TI-83 file in memory.
- Verify the main and alternate CE programs, lengths, checksums, variable headers, corruption rejection and byte-exact round trips. The release builds were also independently decoded with the TI-Toolkit token table.
- Exercise 272 score and boundary cases covering four classes, both layouts and both blank and retained incoming rows.
- Replay 32 seeded routes per class in the main build. Compare the order of screen updates, requested waits, key reads, pauses and turns with T08. Only the version digit is normalized for that comparison. The final banner is checked separately.

All 400 modeled cases passed. The model does not emulate TI-OS or measure
LCD refresh, actual key buffering or frame times.

## On-calculator regression checklist

1. Check the incremental title, copyright and TITAN position. Confirm the signal scrolls away cleanly in each class.
2. Steer with taps and held arrows. Pause with 2nd and resume with ENTER. Compare the classic classes against v83.2 on an original TI-83. Check Turbo at full width.
3. Cross 1,000 points and watch for a single divider. A crash exactly at 1,000 still reports stage 1 because the divider is drawn at the start of the next live frame.
4. Crash at both edges. Check impact, expansion, collapse and the ambulance's final position.
5. Verify the score, stage, class, GOKART CE V2.2, author credit and ending message. Press ENTER and run again.

| Score | 50cc | 100cc | 150cc | CE Turbo |
| --- | --- | --- | --- | --- |
| Below 500 | CRASH AND BURN! | CRASH AND BURN! | WELCOME TO 1998! | BACK AFTER 28 YEARS! |
| 500–1,000 | TRY 100CC NEXT! | WHEEL DONE! | WHEEL DONE! | BACK AFTER 28 YEARS! |
| 1,010–2,000 | TRY 100CC NEXT! | ON A ROLL! | ON A ROLL! | ON A ROLL! |
| 2,010–5,000 | TRY 100CC NEXT! | KART ATTACK! | KART ATTACK! | KART ATTACK! |
| Over 5,000 | TRY 100CC NEXT! | KART ATTACK! | IN CLASS, HUH? / NICE PRIORITIES! | IN CLASS, HUH? / NICE PRIORITIES! |
