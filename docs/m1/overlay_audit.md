# M1.6 ARM9 overlay audit (USA)

Task: M1.6 (Audit every overlay), owner RE.
Status: **Audit done for the USA ROM. Undefined-encoding review and second-person sign-off are pending.**

- ROM SHA-1: `0bec02a27800da1194a48bc92e35de8edee02aee`.
- Tool: `tools/audit_kirby_overlays.py` with the locally built `nds_recompile` (v0.6.12 source).
- Inputs: `kirby-ssu-private/work/overlays/` and `kirby-ssu-private/work/prepare/kirby_arm9.bin`.
- Output: `kirby-ssu-private/work/overlay-audit/{report.json,overlay_*.log,overlay_*.toml}`.

## Summary

- Overlays in table: 157.
- Audited: 156 (main-image pointer candidates only; no overlay needed cross-overlay references).
- Clean audits: 83.
- Audits with undefined encodings: 73.
- Zero-filled data blocks: 1 (overlay 145).
- Functions reported: 51,057. Decoded instructions: 6,731,515.
- Undefined encodings across the logs (distinct ARM/Thumb): 578 / 438.

These are candidate seeds from aligned pointer words, not confirmed function symbols. A clean audit does not prove gameplay correctness.

## Differences from the upstream Europe results

The upstream docs describe 155 overlays with direct main-image pointer candidates, overlay 7 via cross-overlay references, and 72 logs with undefined encodings. The USA ROM gives 156 direct-pointer audits, no cross-overlay-only overlay, and 73 logs with undefined encodings. Do not copy Europe numbers to the USA build.

## Pending

- `tools/review_overlay_undefined.py` was not run. It needs generated overlay C banks (`--generated`), which were not produced yet.
- A second RE person must rerun the audit and sign off.

## Per-overlay audit

| ID | Status | Source | Main ptr candidates | Cross ptr candidates | Used seeds | Functions (total/arm/thumb) | Instructions | Undefined (arm/thumb) |
|---:|---|---|---:|---:|---:|---|---:|---|
| 0 | audited_with_undefined | arm9 | 41 | 0 | 41 | 325 (108/217) | 79307 | 14/11 |
| 1 | audited_with_undefined | arm9 | 13 | 0 | 13 | 555 (467/88) | 193582 | 5/12 |
| 2 | audited_with_undefined | arm9 | 17 | 0 | 17 | 160 (9/151) | 57772 | 4/19 |
| 3 | audited_with_undefined | arm9 | 12 | 0 | 12 | 17 (8/9) | 12159 | 4/8 |
| 4 | audited_clean | arm9 | 3 | 0 | 3 | 10 (10/0) | 331 | 0/0 |
| 5 | audited_clean | arm9 | 5 | 0 | 5 | 34 (34/0) | 1383 | 0/0 |
| 6 | audited_with_undefined | arm9 | 11 | 0 | 11 | 70 (64/6) | 6057 | 0/2 |
| 7 | audited_clean | arm9 | 2 | 0 | 2 | 12 (12/0) | 514 | 0/0 |
| 8 | audited_clean | arm9 | 6 | 0 | 6 | 37 (37/0) | 1704 | 0/0 |
| 9 | audited_clean | arm9 | 6 | 0 | 6 | 63 (63/0) | 5813 | 0/0 |
| 10 | audited_clean | arm9 | 7 | 0 | 7 | 91 (91/0) | 3179 | 0/0 |
| 11 | audited_with_undefined | arm9 | 7 | 0 | 7 | 53 (53/0) | 1981 | 1/0 |
| 12 | audited_with_undefined | arm9 | 9 | 0 | 9 | 188 (188/0) | 10862 | 1/0 |
| 13 | audited_with_undefined | arm9 | 6 | 0 | 6 | 53 (53/0) | 4075 | 1/0 |
| 14 | audited_clean | arm9 | 8 | 0 | 8 | 204 (204/0) | 12902 | 0/0 |
| 15 | audited_clean | arm9 | 6 | 0 | 6 | 32 (32/0) | 3180 | 0/0 |
| 16 | audited_with_undefined | arm9 | 3 | 0 | 3 | 7 (7/0) | 134 | 1/0 |
| 17 | audited_clean | arm9 | 11 | 0 | 11 | 58 (58/0) | 4068 | 0/0 |
| 18 | audited_clean | arm9 | 11 | 0 | 11 | 37 (37/0) | 743 | 0/0 |
| 19 | audited_clean | arm9 | 11 | 0 | 11 | 77 (77/0) | 9347 | 0/0 |
| 20 | audited_clean | arm9 | 11 | 0 | 11 | 75 (75/0) | 4331 | 0/0 |
| 21 | audited_clean | arm9 | 11 | 0 | 11 | 146 (146/0) | 17739 | 0/0 |
| 22 | audited_clean | arm9 | 12 | 0 | 12 | 156 (156/0) | 46606 | 0/0 |
| 23 | audited_with_undefined | arm9 | 2 | 0 | 2 | 16 (1/15) | 1414 | 0/3 |
| 24 | audited_with_undefined | arm9 | 22 | 0 | 22 | 669 (446/223) | 264150 | 5/33 |
| 25 | audited_with_undefined | arm9 | 5 | 0 | 5 | 114 (57/57) | 32661 | 0/14 |
| 26 | audited_with_undefined | arm9 | 14 | 0 | 14 | 1252 (13/1239) | 798793 | 4/163 |
| 27 | audited_with_undefined | arm9 | 15 | 0 | 15 | 966 (618/348) | 145104 | 3/83 |
| 28 | audited_with_undefined | arm9 | 25 | 0 | 25 | 808 (619/189) | 126477 | 1/12 |
| 29 | audited_with_undefined | arm9 | 59 | 0 | 59 | 356 (356/0) | 22698 | 1/0 |
| 30 | audited_with_undefined | arm9 | 41 | 0 | 41 | 174 (174/0) | 10019 | 2/0 |
| 31 | audited_clean | arm9 | 30 | 0 | 30 | 126 (126/0) | 9767 | 0/0 |
| 32 | audited_with_undefined | arm9 | 29 | 0 | 29 | 133 (133/0) | 3796 | 1/0 |
| 33 | audited_clean | arm9 | 34 | 0 | 34 | 138 (138/0) | 25992 | 0/0 |
| 34 | audited_with_undefined | arm9 | 58 | 0 | 58 | 245 (245/0) | 16793 | 1/0 |
| 35 | audited_clean | arm9 | 34 | 0 | 34 | 158 (158/0) | 13615 | 0/0 |
| 36 | audited_clean | arm9 | 40 | 0 | 40 | 176 (176/0) | 10180 | 0/0 |
| 37 | audited_clean | arm9 | 25 | 0 | 25 | 96 (96/0) | 3091 | 0/0 |
| 38 | audited_clean | arm9 | 49 | 0 | 49 | 239 (239/0) | 20910 | 0/0 |
| 39 | audited_with_undefined | arm9 | 41 | 0 | 41 | 174 (174/0) | 9896 | 2/0 |
| 40 | audited_clean | arm9 | 2 | 0 | 2 | 9 (9/0) | 154 | 0/0 |
| 41 | audited_clean | arm9 | 9 | 0 | 9 | 62 (62/0) | 2292 | 0/0 |
| 42 | audited_clean | arm9 | 4 | 0 | 4 | 25 (25/0) | 631 | 0/0 |
| 43 | audited_clean | arm9 | 2 | 0 | 2 | 6 (6/0) | 47 | 0/0 |
| 44 | audited_clean | arm9 | 9 | 0 | 9 | 49 (49/0) | 1824 | 0/0 |
| 45 | audited_clean | arm9 | 5 | 0 | 5 | 27 (27/0) | 714 | 0/0 |
| 46 | audited_clean | arm9 | 2 | 0 | 2 | 19 (19/0) | 975 | 0/0 |
| 47 | audited_clean | arm9 | 9 | 0 | 9 | 124 (124/0) | 10062 | 0/0 |
| 48 | audited_clean | arm9 | 9 | 0 | 9 | 122 (122/0) | 11601 | 0/0 |
| 49 | audited_clean | arm9 | 9 | 0 | 9 | 50 (50/0) | 1867 | 0/0 |
| 50 | audited_clean | arm9 | 2 | 0 | 2 | 19 (19/0) | 974 | 0/0 |
| 51 | audited_clean | arm9 | 6 | 0 | 6 | 63 (63/0) | 2365 | 0/0 |
| 52 | audited_with_undefined | arm9 | 7 | 0 | 7 | 53 (53/0) | 2491 | 1/0 |
| 53 | audited_clean | arm9 | 7 | 0 | 7 | 44 (44/0) | 1811 | 0/0 |
| 54 | audited_clean | arm9 | 7 | 0 | 7 | 74 (74/0) | 6390 | 0/0 |
| 55 | audited_with_undefined | arm9 | 11 | 0 | 11 | 166 (166/0) | 9989 | 1/0 |
| 56 | audited_clean | arm9 | 7 | 0 | 7 | 76 (76/0) | 4601 | 0/0 |
| 57 | audited_clean | arm9 | 7 | 0 | 7 | 78 (78/0) | 6350 | 0/0 |
| 58 | audited_with_undefined | arm9 | 11 | 0 | 11 | 159 (159/0) | 10651 | 1/0 |
| 59 | audited_clean | arm9 | 5 | 0 | 5 | 44 (44/0) | 1715 | 0/0 |
| 60 | audited_clean | arm9 | 3 | 0 | 3 | 17 (17/0) | 202 | 0/0 |
| 61 | audited_clean | arm9 | 11 | 0 | 11 | 52 (52/0) | 3022 | 0/0 |
| 62 | audited_clean | arm9 | 13 | 0 | 13 | 82 (82/0) | 3689 | 0/0 |
| 63 | audited_with_undefined | arm9 | 21 | 0 | 21 | 140 (138/2) | 31904 | 0/2 |
| 64 | audited_clean | arm9 | 18 | 0 | 18 | 150 (150/0) | 7453 | 0/0 |
| 65 | audited_with_undefined | arm9 | 19 | 0 | 19 | 154 (153/1) | 8982 | 0/1 |
| 66 | audited_clean | arm9 | 6 | 0 | 6 | 40 (40/0) | 1645 | 0/0 |
| 67 | audited_with_undefined | arm9 | 31 | 0 | 31 | 199 (189/10) | 14904 | 0/9 |
| 68 | audited_with_undefined | arm9 | 21 | 0 | 21 | 134 (132/2) | 29671 | 0/2 |
| 69 | audited_clean | arm9 | 13 | 0 | 13 | 83 (83/0) | 3779 | 0/0 |
| 70 | audited_clean | arm9 | 15 | 0 | 15 | 81 (81/0) | 2655 | 0/0 |
| 71 | audited_with_undefined | arm9 | 6 | 0 | 6 | 50 (50/0) | 656 | 1/0 |
| 72 | audited_clean | arm9 | 11 | 0 | 11 | 62 (62/0) | 1011 | 0/0 |
| 73 | audited_clean | arm9 | 4 | 0 | 4 | 21 (21/0) | 426 | 0/0 |
| 74 | audited_clean | arm9 | 13 | 0 | 13 | 90 (90/0) | 2734 | 0/0 |
| 75 | audited_clean | arm9 | 10 | 0 | 10 | 45 (45/0) | 1657 | 0/0 |
| 76 | audited_clean | arm9 | 10 | 0 | 10 | 34 (34/0) | 908 | 0/0 |
| 77 | audited_clean | arm9 | 10 | 0 | 10 | 54 (54/0) | 1937 | 0/0 |
| 78 | audited_with_undefined | arm9 | 13 | 0 | 13 | 86 (86/0) | 5707 | 2/0 |
| 79 | audited_clean | arm9 | 16 | 0 | 16 | 136 (136/0) | 8317 | 0/0 |
| 80 | audited_clean | arm9 | 16 | 0 | 16 | 94 (94/0) | 5902 | 0/0 |
| 81 | audited_clean | arm9 | 17 | 0 | 17 | 123 (123/0) | 4193 | 0/0 |
| 82 | audited_clean | arm9 | 9 | 0 | 9 | 31 (31/0) | 849 | 0/0 |
| 83 | audited_clean | arm9 | 10 | 0 | 10 | 42 (42/0) | 1923 | 0/0 |
| 84 | audited_with_undefined | arm9 | 10 | 0 | 10 | 75 (75/0) | 6003 | 1/0 |
| 85 | audited_with_undefined | arm9 | 17 | 0 | 17 | 185 (185/0) | 5193 | 3/0 |
| 86 | audited_with_undefined | arm9 | 4 | 0 | 4 | 48 (48/0) | 1946 | 1/0 |
| 87 | audited_with_undefined | arm9 | 425 | 0 | 425 | 2036 (1991/45) | 639609 | 6/12 |
| 88 | audited_with_undefined | arm9 | 412 | 0 | 412 | 1777 (1767/10) | 121354 | 4/1 |
| 89 | audited_clean | arm9 | 2 | 0 | 2 | 11 (11/0) | 280 | 0/0 |
| 90 | audited_with_undefined | arm9 | 60 | 0 | 60 | 687 (687/0) | 73052 | 5/0 |
| 91 | audited_with_undefined | arm9 | 59 | 0 | 59 | 804 (732/72) | 186564 | 1/25 |
| 92 | audited_with_undefined | arm9 | 259 | 0 | 259 | 993 (993/0) | 83255 | 3/0 |
| 93 | audited_with_undefined | arm9 | 40 | 0 | 40 | 211 (211/0) | 12248 | 1/0 |
| 94 | audited_with_undefined | arm9 | 256 | 0 | 256 | 1281 (1281/0) | 384399 | 2/0 |
| 95 | audited_clean | arm9 | 165 | 0 | 165 | 690 (690/0) | 38205 | 0/0 |
| 96 | audited_with_undefined | arm9 | 137 | 0 | 137 | 436 (436/0) | 18904 | 2/0 |
| 97 | audited_with_undefined | arm9 | 255 | 0 | 255 | 991 (991/0) | 72361 | 1/0 |
| 98 | audited_with_undefined | arm9 | 251 | 0 | 251 | 965 (965/0) | 83096 | 3/0 |
| 99 | audited_with_undefined | arm9 | 410 | 0 | 410 | 1663 (1662/1) | 108922 | 1/1 |
| 100 | audited_with_undefined | arm9 | 258 | 0 | 258 | 980 (980/0) | 63955 | 2/0 |
| 101 | audited_with_undefined | arm9 | 342 | 0 | 342 | 1365 (1365/0) | 77498 | 1/0 |
| 102 | audited_with_undefined | arm9 | 257 | 0 | 257 | 1043 (1043/0) | 59017 | 3/0 |
| 103 | audited_with_undefined | arm9 | 333 | 0 | 333 | 1399 (1399/0) | 85169 | 6/0 |
| 104 | audited_with_undefined | arm9 | 355 | 0 | 355 | 1432 (1432/0) | 100849 | 1/0 |
| 105 | audited_clean | arm9 | 58 | 0 | 58 | 320 (320/0) | 58164 | 0/0 |
| 106 | audited_with_undefined | arm9 | 336 | 0 | 336 | 1527 (1527/0) | 198290 | 3/0 |
| 107 | audited_with_undefined | arm9 | 103 | 0 | 103 | 460 (460/0) | 80400 | 1/0 |
| 108 | audited_clean | arm9 | 367 | 0 | 367 | 1534 (1534/0) | 122208 | 0/0 |
| 109 | audited_with_undefined | arm9 | 133 | 0 | 133 | 655 (655/0) | 65325 | 1/0 |
| 110 | audited_with_undefined | arm9 | 47 | 0 | 47 | 286 (286/0) | 21910 | 2/0 |
| 111 | audited_with_undefined | arm9 | 257 | 0 | 257 | 972 (972/0) | 190342 | 1/0 |
| 112 | audited_with_undefined | arm9 | 165 | 0 | 165 | 640 (640/0) | 165032 | 2/0 |
| 113 | audited_with_undefined | arm9 | 336 | 0 | 336 | 1291 (1291/0) | 222118 | 6/0 |
| 114 | audited_with_undefined | arm9 | 341 | 0 | 341 | 1288 (1288/0) | 107675 | 2/0 |
| 115 | audited_with_undefined | arm9 | 410 | 0 | 410 | 1872 (1870/2) | 134473 | 0/2 |
| 116 | audited_with_undefined | arm9 | 400 | 0 | 400 | 1734 (1734/0) | 126124 | 1/0 |
| 117 | audited_with_undefined | arm9 | 23 | 0 | 23 | 258 (243/15) | 33511 | 2/2 |
| 118 | audited_clean | arm9 | 2 | 0 | 2 | 16 (16/0) | 251 | 0/0 |
| 119 | audited_with_undefined | arm9 | 47 | 0 | 47 | 373 (370/3) | 15147 | 4/0 |
| 120 | audited_with_undefined | arm9 | 471 | 0 | 471 | 1471 (1469/2) | 150029 | 121/2 |
| 121 | audited_with_undefined | arm9 | 51 | 0 | 51 | 163 (163/0) | 4657 | 7/0 |
| 122 | audited_with_undefined | arm9 | 125 | 0 | 125 | 710 (691/19) | 120630 | 3/5 |
| 123 | audited_clean | arm9 | 2 | 0 | 2 | 16 (16/0) | 855 | 0/0 |
| 124 | audited_with_undefined | arm9 | 42 | 0 | 42 | 203 (203/0) | 9905 | 2/0 |
| 125 | audited_with_undefined | arm9 | 23 | 0 | 23 | 103 (103/0) | 3556 | 7/0 |
| 126 | audited_clean | arm9 | 19 | 0 | 19 | 86 (86/0) | 4020 | 0/0 |
| 127 | audited_clean | arm9 | 22 | 0 | 22 | 76 (76/0) | 4172 | 0/0 |
| 128 | audited_clean | arm9 | 12 | 0 | 12 | 56 (56/0) | 1213 | 0/0 |
| 129 | audited_with_undefined | arm9 | 28 | 0 | 28 | 86 (86/0) | 2994 | 1/0 |
| 130 | audited_with_undefined | arm9 | 26 | 0 | 26 | 89 (89/0) | 2619 | 1/0 |
| 131 | audited_with_undefined | arm9 | 65 | 0 | 65 | 278 (278/0) | 21593 | 11/0 |
| 132 | audited_with_undefined | arm9 | 36 | 0 | 36 | 164 (164/0) | 8575 | 3/0 |
| 133 | audited_with_undefined | arm9 | 60 | 0 | 60 | 312 (312/0) | 44790 | 7/0 |
| 134 | audited_clean | arm9 | 9 | 0 | 9 | 33 (33/0) | 957 | 0/0 |
| 135 | audited_clean | arm9 | 3 | 0 | 3 | 17 (17/0) | 335 | 0/0 |
| 136 | audited_clean | arm9 | 8 | 0 | 8 | 47 (47/0) | 1167 | 0/0 |
| 137 | audited_clean | arm9 | 4 | 0 | 4 | 27 (27/0) | 856 | 0/0 |
| 138 | audited_clean | arm9 | 6 | 0 | 6 | 34 (34/0) | 908 | 0/0 |
| 139 | audited_clean | arm9 | 8 | 0 | 8 | 68 (68/0) | 2806 | 0/0 |
| 140 | audited_clean | arm9 | 5 | 0 | 5 | 41 (41/0) | 361 | 0/0 |
| 141 | audited_clean | arm9 | 3 | 0 | 3 | 33 (33/0) | 1388 | 0/0 |
| 142 | audited_clean | arm9 | 8 | 0 | 8 | 48 (48/0) | 1832 | 0/0 |
| 143 | audited_clean | arm9 | 4 | 0 | 4 | 40 (40/0) | 647 | 0/0 |
| 144 | audited_clean | arm9 | 3 | 0 | 3 | 30 (30/0) | 1298 | 0/0 |
| 145 | zero_filled_data |  | 0 | 4 |  |  |  |  |
| 146 | audited_clean | arm9 | 11 | 0 | 11 | 43 (43/0) | 1448 | 0/0 |
| 147 | audited_clean | arm9 | 11 | 0 | 11 | 70 (70/0) | 10476 | 0/0 |
| 148 | audited_clean | arm9 | 8 | 0 | 8 | 24 (24/0) | 368 | 0/0 |
| 149 | audited_with_undefined | arm9 | 548 | 0 | 548 | 1382 (1335/47) | 287326 | 156/4 |
| 150 | audited_with_undefined | arm9 | 343 | 0 | 343 | 893 (877/16) | 43369 | 129/6 |
| 151 | audited_clean | arm9 | 58 | 0 | 58 | 183 (183/0) | 5633 | 0/0 |
| 152 | audited_clean | arm9 | 27 | 0 | 27 | 83 (83/0) | 2288 | 0/0 |
| 153 | audited_clean | arm9 | 19 | 0 | 19 | 65 (65/0) | 974 | 0/0 |
| 154 | audited_clean | arm9 | 33 | 0 | 33 | 92 (92/0) | 942 | 0/0 |
| 155 | audited_clean | arm9 | 21 | 0 | 21 | 56 (56/0) | 1822 | 0/0 |
| 156 | audited_with_undefined | arm9 | 17 | 0 | 17 | 68 (60/8) | 7102 | 1/4 |
