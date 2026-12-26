# M1.7 Open items — ARM9 main image (USA)

Task: M1.7 (Classify code and data boundaries), owner RE.
Status: **Updated draft after the switch-table fix. Not filed as GitHub issues yet.**

- ROM: USA, SHA-1 `0bec02a27800da1194a48bc92e35de8edee02aee`.
- Source: audit after switch-table entry points were added (`kirby-ssu-private/work/arm9_audit_after_swtab2.*`).
- Scope: open items left after the fix. Closed items are in the appendix.
- Rule: one ID is one open item. IDs are stable for issue filing.

## Summary

| Group | IDs | Count | Owner | Blocks runtime? |
|---|---|---:|---|---|
| Computed entry jumps (`add pc`, AL) | CJ-01..CJ-02 | 2 | RE | Unknown until traced |
| Computed branches (`bx`) | BX-01..BX-06 | 6 | Runtime | Unknown until run |
| Computed jump (`mov pc, r6`) | MJ-01 | 1 | RE | Unknown until traced |
| Indirect calls (`blx rN`) | BL-01..BL-62 | 62 | Runtime | Unknown until run |
| Relocation scan I/O wait loop | RS-01 | 1 | RE/Build | Maybe (missing copies) |
| **Total open** | | **72** | | |

## Closed since the first draft

- **31 `addls pc, pc, rX, lsl #2` switch tables** (JT-01..JT-31): 153 table entry addresses added as function entries. **153/153 are now in the dispatch table.** All 31 tables are covered.
- **Data range tail DR-01** (`0x0203F890..0x0203FCF8`): added to the USA `DATA_RANGES`. No collisions. No function lies in the gap.
- Full rebuild: exit 0. ARM9 functions went from 2,917 to 3,741. The undefined word count stays 0.
- The new code exposed 4 new `blx` sites and 1 new computed-entry `add pc` site (`0x02036040`). The 153 table stubs and the code they reach raised ARM9 functions from 2,917 to 3,741 and revealed 102 unique case targets; all 102 are now in the dispatch table.

## CJ: Computed entry jumps

These `add pc, pc, rX, lsl #2` sites jump into an unrolled code sequence, not into a branch-stub table. The target depends on a computed register. They need a traced range or data classification.

| ID | Site | In function | Instruction | Classification | Owner | Next action |
|---|---|---|---|---|---|---|
| CJ-01 | `0x02035E4C` | `0x02035DE0` | `add r15,r15,r2,lsl #2` | Code, computed entry into unrolled code; target unknown | RE | Trace the index register range, add the reachable block starts as entry points, or mark as data if the path is dead |
| CJ-02 | `0x02036040` | `0x02036004` | `add r15,r15,r2,lsl #2` | Code, computed entry into unrolled code; target unknown | RE | Trace the index register range, add the reachable block starts as entry points, or mark as data if the path is dead |

## BX: Computed branches

| ID | Site | In function | Instruction | Classification | Owner | Next action |
|---|---|---|---|---|---|---|
| BX-01 | `0x01FFDF8C` | `0x01FFDF68` | `bx r0` | Code, computed branch; target unknown | Runtime | Run M1.8 with dispatch-miss logging; add the target as an entry point if it misses |
| BX-02 | `0x01FFE058` | `0x01FFE038` | `bx r3` | Code, computed branch; target unknown | Runtime | Run M1.8 with dispatch-miss logging; add the target as an entry point if it misses |
| BX-03 | `0x01FFE1D0` | `0x01FFE1A0` | `bx r12` | Code, computed branch; target unknown | Runtime | Run M1.8 with dispatch-miss logging; add the target as an entry point if it misses |
| BX-04 | `0x02011874` | `0x02011854` | `bx r1` | Code, computed branch; target unknown | Runtime | Run M1.8 with dispatch-miss logging; add the target as an entry point if it misses |
| BX-05 | `0x0201F648` | `0x0201F638` | `bxne r12` | Code, computed branch; target unknown | Runtime | Run M1.8 with dispatch-miss logging; add the target as an entry point if it misses |
| BX-06 | `0x0201F79C` | `0x0201F784` | `bx r12` | Code, computed branch; target unknown | Runtime | Run M1.8 with dispatch-miss logging; add the target as an entry point if it misses |

## MJ: Computed jump

| ID | Site | In function | Instruction | Classification | Owner | Next action |
|---|---|---|---|---|---|---|
| MJ-01 | `0x0204149C` | `0x02041494` | `mov r15,r6` | Code, computed jump; target unknown | RE | Trace the register at this site; seed the target or mark the path dead |

## BL: Indirect calls (`blx rN`)

These are real calls through a register or function pointer. The static finder cannot resolve the target. They emit normal runtime dispatch, so a target is safe only if another path already seeded it.

| ID | Site | In function | Instruction | Owner | Next action |
|---|---|---|---|---|---|
| BL-01 | `0x0200126C` | `0x02001258` | `blx r0` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-02 | `0x02001280` | `0x02001270` | `blx r0` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-03 | `0x02001294` | `0x02001284` | `blx r0` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-04 | `0x02001540` | `0x02001530` | `blx r0` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-05 | `0x0200253C` | `0x0200252C` | `blx r0` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-06 | `0x0200E5F4` | `0x0200E5E4` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-07 | `0x0200E91C` | `0x0200E8E4` | `blx r2` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-08 | `0x0200E958` | `0x0200E954` | `blx r2` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-09 | `0x0200EA08` | `0x0200E9E4` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-10 | `0x0200EA34` | `0x0200EA10` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-11 | `0x0200EA78` | `0x0200EA48` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-12 | `0x0200EC58` | `0x0200EC1C` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-13 | `0x0200EC60` | `0x0200EC60` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-14 | `0x0200ECFC` | `0x0200ECC0` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-15 | `0x0200ED04` | `0x0200ED04` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-16 | `0x020141E8` | `0x020141DC` | `blx r0` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-17 | `0x02014248` | `0x02014234` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-18 | `0x020153B4` | `0x020153B4` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-19 | `0x020153E4` | `0x020153E4` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-20 | `0x02015414` | `0x020153F0` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-21 | `0x02015434` | `0x02015434` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-22 | `0x02019660` | `0x02019650` | `blx r6` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-23 | `0x0201B920` | `0x0201B904` | `blx r12` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-24 | `0x0201BAA4` | `0x0201BA88` | `blx r12` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-25 | `0x0201C9BC` | `0x0201C9A4` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-26 | `0x0201CA1C` | `0x0201CA14` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-27 | `0x0201CCC4` | `0x0201CC94` | `blx r14` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-28 | `0x0201CCDC` | `0x0201CCC8` | `blx r12` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-29 | `0x0201CD04` | `0x0201CCE0` | `blx r12` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-30 | `0x0201DF00` | `0x0201DEEC` | `blx r6` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-31 | `0x0201DF80` | `0x0201DF70` | `blx r7` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-32 | `0x0201E36C` | `0x0201E354` | `blx r2` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-33 | `0x0201E384` | `0x0201E370` | `blx r2` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-34 | `0x0201E688` | `0x0201E664` | `blx r2` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-35 | `0x02020310` | `0x0202030C` | `blx r8` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-36 | `0x020220A0` | `0x02022074` | `blx r3` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-37 | `0x020221BC` | `0x0202216C` | `blx r2` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-38 | `0x0202222C` | `0x02022218` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-39 | `0x02022E6C` | `0x02022E4C` | `blx r2` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-40 | `0x02022F14` | `0x02022F04` | `blx r2` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-41 | `0x02023140` | `0x02023128` | `blx r2` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-42 | `0x020240C8` | `0x020240BC` | `blx r0` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-43 | `0x020241C0` | `0x020241AC` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-44 | `0x020243FC` | `0x020243E8` | `blx r3` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-45 | `0x02024710` | `0x020246FC` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-46 | `0x02024724` | `0x02024714` | `blx r3` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-47 | `0x02024734` | `0x02024728` | `blx r2` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-48 | `0x0202479C` | `0x02024794` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-49 | `0x020247B0` | `0x020247A0` | `blx r3` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-50 | `0x020247C4` | `0x020247B4` | `blx r3` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-51 | `0x020247D4` | `0x020247C8` | `blx r2` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-52 | `0x02024834` | `0x0202482C` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-53 | `0x02024848` | `0x02024838` | `blx r3` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-54 | `0x0202485C` | `0x0202484C` | `blx r3` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-55 | `0x0202486C` | `0x02024860` | `blx r2` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-56 | `0x02025108` | `0x020250FC` | `blx r3` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-57 | `0x0202519C` | `0x02025190` | `blx r3` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-58 | `0x02026038` | `0x02026030` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-59 | `0x020278B4` | `0x020278A4` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-60 | `0x0202791C` | `0x02027918` | `blx r5` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-61 | `0x02027CD8` | `0x02027CC4` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-62 | `0x020361F4` | `0x020361F4` | `blx r0` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |

## RS: Relocation scan I/O wait loop

| ID | Site | Classification | Owner | Next action |
|---|---|---|---|---|
| RS-01 | `0x02021E80..0x02021ED4` | Scan-loop blocker, not code blocking. Polls I/O register `0x04000180` forever in the sealed scan bus. | RE/Build | Stop the scan cleanly on I/O wait loops and report the reason. If M1.8 boot misses a copied address, add a `[[code_copy]]` entry. |

## Appendix A: Closed switch tables (31)

All entry addresses are in the dispatch table. Branch targets are the case bodies reached by the stub branches.

| ID | Site | In function | Entries | Entry addresses | All in dispatch | Case targets in dispatch |
|---|---|---|---:|---|---|---|
| JT-01 | `0x0200269C` | `0x02002698` | 8 | `0x020026A4`..`0x020026C0` | yes (8/8) | 8/8 |
| JT-02 | `0x02002A7C` | `0x02002A74` | 4 | `0x02002A84`..`0x02002A90` | yes (4/4) | 4/4 |
| JT-03 | `0x02002B48` | `0x02002B34` | 4 | `0x02002B50`..`0x02002B5C` | yes (4/4) | 4/4 |
| JT-04 | `0x02002CD8` | `0x02002CD0` | 4 | `0x02002CE0`..`0x02002CEC` | yes (4/4) | 4/4 |
| JT-28 | `0x02002D48` | `0x02002D40` | 4 | `0x02002D50`..`0x02002D5C` | yes (4/4) | 4/4 |
| JT-05 | `0x02002EB0` | `0x02002EA8` | 13 | `0x02002EB8`..`0x02002EE8` | yes (13/13) | 13/13 |
| JT-29 | `0x02009350` | `0x0200934C` | 4 | `0x02009358`..`0x02009364` | yes (4/4) | 4/4 |
| JT-06 | `0x0200BCC8` | `0x0200BCC4` | 4 | `0x0200BCD0`..`0x0200BCDC` | yes (4/4) | 4/4 |
| JT-07 | `0x0200BD14` | `0x0200BD04` | 4 | `0x0200BD1C`..`0x0200BD28` | yes (4/4) | 4/4 |
| JT-08 | `0x0200CAA8` | `0x0200CAA4` | 4 | `0x0200CAB0`..`0x0200CABC` | yes (4/4) | 4/4 |
| JT-09 | `0x0200CC08` | `0x0200CBFC` | 7 | `0x0200CC10`..`0x0200CC28` | yes (7/7) | 7/7 |
| JT-10 | `0x02010CE0` | `0x02010CD4` | 4 | `0x02010CE8`..`0x02010CF4` | yes (4/4) | 3/3 |
| JT-11 | `0x02012E20` | `0x02012E18` | 4 | `0x02012E28`..`0x02012E34` | yes (4/4) | 4/4 |
| JT-12 | `0x02012E70` | `0x02012E68` | 4 | `0x02012E78`..`0x02012E84` | yes (4/4) | 4/4 |
| JT-13 | `0x02012EC0` | `0x02012EB8` | 4 | `0x02012EC8`..`0x02012ED4` | yes (4/4) | 4/4 |
| JT-14 | `0x02012F10` | `0x02012F08` | 4 | `0x02012F18`..`0x02012F24` | yes (4/4) | 4/4 |
| JT-15 | `0x0201308C` | `0x02013084` | 4 | `0x02013094`..`0x020130A0` | yes (4/4) | 4/4 |
| JT-16 | `0x020130DC` | `0x020130D4` | 4 | `0x020130E4`..`0x020130F0` | yes (4/4) | 4/4 |
| JT-17 | `0x0201312C` | `0x02013124` | 4 | `0x02013134`..`0x02013140` | yes (4/4) | 4/4 |
| JT-18 | `0x020131EC` | `0x020131E4` | 4 | `0x020131F4`..`0x02013200` | yes (4/4) | 4/4 |
| JT-19 | `0x0201323C` | `0x02013234` | 4 | `0x02013244`..`0x02013250` | yes (4/4) | 4/4 |
| JT-20 | `0x02013350` | `0x02013348` | 4 | `0x02013358`..`0x02013364` | yes (4/4) | 4/4 |
| JT-21 | `0x02013464` | `0x0201345C` | 4 | `0x0201346C`..`0x02013478` | yes (4/4) | 4/4 |
| JT-22 | `0x02013894` | `0x02013890` | 4 | `0x0201389C`..`0x020138A8` | yes (4/4) | 3/3 |
| JT-23 | `0x02013F84` | `0x02013F80` | 4 | `0x02013F8C`..`0x02013F98` | yes (4/4) | 4/4 |
| JT-24 | `0x0201BC10` | `0x0201BC08` | 4 | `0x0201BC18`..`0x0201BC24` | yes (4/4) | 4/4 |
| JT-30 | `0x0201CBE4` | `0x0201CBD8` | 4 | `0x0201CBEC`..`0x0201CBF8` | yes (4/4) | 4/4 |
| JT-25 | `0x0201F28C` | `0x0201F284` | 7 | `0x0201F294`..`0x0201F2AC` | yes (7/7) | 7/7 |
| JT-26 | `0x0201F370` | `0x0201F368` | 7 | `0x0201F378`..`0x0201F390` | yes (7/7) | 7/7 |
| JT-31 | `0x02021C0C` | `0x02021BE4` | 6 | `0x02021C14`..`0x02021C28` | yes (6/6) | 6/6 |
| JT-27 | `0x020221C8` | `0x020221C0` | 9 | `0x020221D0`..`0x020221F0` | yes (9/9) | 9/9 |

## Appendix B: Resolved return shapes (12, not open)

| Kind | Count | Sites |
|---|---:|---|
| return | 9 | `0x0203FE48`, `0x0203FE78`, `0x0203FE8C`, `0x0203FEC4`, `0x020401AC`, `0x020405A0`, `0x020409F0`, `0x02042DEC`, `0x02044000` |
| stack_return | 2 | `0x01FFDFF4`, `0x01FFE034` |
| exception_return | 1 | `0x0201EBE8` |

## Verification status

- Static classification and rebuild: done.
- Next action owners: assigned above.
- Review with Runtime: **pending**.
- GitHub issues: **not filed**.
