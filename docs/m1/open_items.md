# M1.7 Open items — ARM9 main image (USA)

Task: M1.7 (Classify code and data boundaries), owner RE.
Status: **Draft for review. Not filed as GitHub issues yet.**

- ROM: USA, SHA-1 `0bec02a27800da1194a48bc92e35de8edee02aee`.
- Source: audit after the data range was added (`kirby-ssu-private/work/arm9_audit_after_data_range.*`).
- Scope: the 105 unique unknown indirect sites left after the data range, plus data-boundary and relocation-scan items.
- Resolved sites: 12 return shapes, listed in the appendix. They are not open.
- Rule: one ID is one open item. IDs are stable for issue filing.

## Summary

| Group | IDs | Count | Owner | Blocks runtime? |
|---|---|---:|---|---|
| Switch jump tables (`addls pc`) | JT-01..JT-27 | 27 | RE | Yes, if the path runs: all table entry addresses are missing from the dispatch table |
| Computed entry jump (`add pc`) | CJ-01 | 1 | RE | Unknown until traced |
| Computed branches (`bx`) | BX-01..BX-06 | 6 | Runtime | Unknown until run |
| Computed jump (`mov pc, r6`) | MJ-01 | 1 | RE | Unknown until traced |
| Indirect calls (`blx rN`) | BL-01..BL-58 | 58 | Runtime | Unknown until run |
| Data range tail after `0x0203F890` | DR-01 | 1 | RE | No |
| Relocation scan I/O wait loop | RS-01 | 1 | RE/Build | Maybe (missing copies) |
| **Total open** | | **95** | | |

## JT: Switch jump tables

- The 27 `addls pc, pc, rX, lsl #2` sites have 135 table entry addresses. **0 of 135 are in the dispatch table.**
- The table entries are small branch stubs (or one return stub). The branch targets are the case bodies: 91 unique targets; only 9 of them are function starts in the dispatch table.
- Generated code does `runtime_dispatch(table_entry)`. Without the entry address in the bank, that path stops with `dispatch miss`.
- Next action for every JT item: add every entry address as a function entry (`[[extra_func]]` / `entry_point`), emit the stub, rerun the audit, and confirm the entry appears in `kirby_arm9_dispatch.c`. Do not seed the branch targets as replacements: the CPU first executes the branch stub at the table entry address.

| ID | Site | In function | Index reg | Entries | Entry addresses (all missing) | Case targets (B targets) |
|---|---|---|---|---:|---|---|
| JT-01 | `0x0200269C` | `0x02002698` | r1 | 8 | `0x020026A4`..`0x020026C0` (8) | `0x020026C4`, `0x020026EC`, `0x020026DC`, `0x02002700`, `0x02002710`, `0x02002720`, `0x02002730`, `0x02002740` |
| JT-02 | `0x02002A7C` | `0x02002A74` | r0 | 4 | `0x02002A84`..`0x02002A90` (4) | `0x02002B1C`, `0x02002A94`, `0x02002AC0`, `0x02002AEC` |
| JT-03 | `0x02002B48` | `0x02002B34` | r4 | 4 | `0x02002B50`..`0x02002B5C` (4) | `0x02002B60`, `0x02002B9C`, `0x02002BD0`, `0x02002C08` |
| JT-04 | `0x02002CD8` | `0x02002CD0` | r0 | 4 | `0x02002CE0`..`0x02002CEC` (4) | `0x02002CF0` |
| JT-05 | `0x02002EB0` | `0x02002EA8` | r5 | 13 | `0x02002EB8`..`0x02002EE8` (13) | `0x02002EEC`, `0x02002EF8`, `0x02002F08`, `0x02002F18`, `0x02002F28`, `0x02002F44` |
| JT-06 | `0x0200BCC8` | `0x0200BCC4` | r4 | 4 | `0x0200BCD0`..`0x0200BCDC` (4) | `0x0200BCE0`, `0x0200BCE4` |
| JT-07 | `0x0200BD14` | `0x0200BD04` | r0 | 4 | `0x0200BD1C`..`0x0200BD28` (4) | `0x0200BD2C`, `0x0200BD38`, `0x0200BD44`, `0x0200BD50` |
| JT-08 | `0x0200CAA8` | `0x0200CAA4` | r4 | 4 | `0x0200CAB0`..`0x0200CABC` (4) | `0x0200CAC0`, `0x0200CAE0` |
| JT-09 | `0x0200CC08` | `0x0200CBFC` | r0 | 7 | `0x0200CC10`..`0x0200CC28` (7) | `0x0200CC9C`, `0x0200CC2C`, `0x0200CC3C`, `0x0200CC44`, `0x0200CC54`, `0x0200CC80`, `0x0200CC90` |
| JT-10 | `0x02010CE0` | `0x02010CD4` | r4 | 4 | `0x02010CE8`..`0x02010CF4` (4) | `0x02010CF8`, `0x02010D18`, `0x02010D98` |
| JT-11 | `0x02012E20` | `0x02012E18` | r0 | 4 | `0x02012E28`..`0x02012E34` (4) | `0x02012E38`, `0x02012E4C` |
| JT-12 | `0x02012E70` | `0x02012E68` | r0 | 4 | `0x02012E78`..`0x02012E84` (4) | `0x02012E88`, `0x02012E9C` |
| JT-13 | `0x02012EC0` | `0x02012EB8` | r0 | 4 | `0x02012EC8`..`0x02012ED4` (4) | `0x02012ED8`, `0x02012EEC` |
| JT-14 | `0x02012F10` | `0x02012F08` | r0 | 4 | `0x02012F18`..`0x02012F24` (4) | `0x02012F28`, `0x02012F3C`, `0x02012F50` |
| JT-15 | `0x0201308C` | `0x02013084` | r0 | 4 | `0x02013094`..`0x020130A0` (4) | `0x020130A4`, `0x020130B8` |
| JT-16 | `0x020130DC` | `0x020130D4` | r0 | 4 | `0x020130E4`..`0x020130F0` (4) | `0x020130F4`, `0x02013108` |
| JT-17 | `0x0201312C` | `0x02013124` | r0 | 4 | `0x02013134`..`0x02013140` (4) | `0x02013144`, `0x02013158` |
| JT-18 | `0x020131EC` | `0x020131E4` | r0 | 4 | `0x020131F4`..`0x02013200` (4) | `0x02013204`, `0x02013218` |
| JT-19 | `0x0201323C` | `0x02013234` | r0 | 4 | `0x02013244`..`0x02013250` (4) | `0x02013254`, `0x02013268` |
| JT-20 | `0x02013350` | `0x02013348` | r0 | 4 | `0x02013358`..`0x02013364` (4) | `0x02013368`, `0x0201337C` |
| JT-21 | `0x02013464` | `0x0201345C` | r0 | 4 | `0x0201346C`..`0x02013478` (4) | `0x0201347C`, `0x020134D0`, `0x020134A4` |
| JT-22 | `0x02013894` | `0x02013890` | r4 | 4 | `0x0201389C`..`0x020138A8` (4) | `0x020138AC`, `0x020138FC`, `0x020138D0` |
| JT-23 | `0x02013F84` | `0x02013F80` | r1 | 4 | `0x02013F8C`..`0x02013F98` (4) | `0x02013F9C`, `0x02013FC0` |
| JT-24 | `0x0201BC10` | `0x0201BC08` | r0 | 4 | `0x0201BC18`..`0x0201BC24` (4) | `0x0201BC28`, `0x0201BC70`, `0x0201BC94`, `0x0201BC4C` |
| JT-25 | `0x0201F28C` | `0x0201F284` | r0 | 7 | `0x0201F294`..`0x0201F2AC` (7) | `0x0201F2B0`, `0x0201F340`, `0x0201F2B8`, `0x0201F2E8`, `0x0201F2F0`, `0x0201F330`, `0x0201F338` |
| JT-26 | `0x0201F370` | `0x0201F368` | r0 | 7 | `0x0201F378`..`0x0201F390` (7) | `0x0201F394`, `0x0201F3EC`, `0x0201F39C`, `0x0201F3CC`, `0x0201F3D4`, `0x0201F3DC`, `0x0201F3E4` |
| JT-27 | `0x020221C8` | `0x020221C0` | r4 | 9 | `0x020221D0`..`0x020221F0` (9) | `0x020221F4`, `0x02022218`, `0x020221FC` |

## CJ: Computed entry jump

| ID | Site | In function | Instruction | Classification | Next action |
|---|---|---|---|---|---|
| CJ-01 | `0x02035E4C` | `0x02035DE0` | `add r15,r15,r2,lsl #2` | Code, computed entry into the unrolled code after `0x02035E54` | Trace `r2` range, add the reachable block starts as entry points, or mark as data if the path is dead |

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
| MJ-01 | `0x0204149C` | `0x02041494` | `mov r15,r6` | Code, computed jump; target unknown | RE | Trace `r6` at this site; seed the target or mark the path dead |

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
| BL-22 | `0x0201B920` | `0x0201B904` | `blx r12` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-23 | `0x0201BAA4` | `0x0201BA88` | `blx r12` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-24 | `0x0201C9BC` | `0x0201C9A4` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-25 | `0x0201CA1C` | `0x0201CA14` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-26 | `0x0201DF00` | `0x0201DEEC` | `blx r6` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-27 | `0x0201DF80` | `0x0201DF70` | `blx r7` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-28 | `0x0201E36C` | `0x0201E354` | `blx r2` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-29 | `0x0201E384` | `0x0201E370` | `blx r2` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-30 | `0x0201E688` | `0x0201E664` | `blx r2` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-31 | `0x02020310` | `0x0202030C` | `blx r8` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-32 | `0x020220A0` | `0x02022074` | `blx r3` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-33 | `0x020221BC` | `0x0202216C` | `blx r2` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-34 | `0x0202222C` | `0x02022218` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-35 | `0x02022E6C` | `0x02022E4C` | `blx r2` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-36 | `0x02022F14` | `0x02022F04` | `blx r2` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-37 | `0x02023140` | `0x02023128` | `blx r2` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-38 | `0x020240C8` | `0x020240BC` | `blx r0` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-39 | `0x020241C0` | `0x020241AC` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-40 | `0x020243FC` | `0x020243E8` | `blx r3` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-41 | `0x02024710` | `0x020246FC` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-42 | `0x02024724` | `0x02024714` | `blx r3` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-43 | `0x02024734` | `0x02024728` | `blx r2` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-44 | `0x0202479C` | `0x02024794` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-45 | `0x020247B0` | `0x020247A0` | `blx r3` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-46 | `0x020247C4` | `0x020247B4` | `blx r3` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-47 | `0x020247D4` | `0x020247C8` | `blx r2` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-48 | `0x02024834` | `0x0202482C` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-49 | `0x02024848` | `0x02024838` | `blx r3` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-50 | `0x0202485C` | `0x0202484C` | `blx r3` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-51 | `0x0202486C` | `0x02024860` | `blx r2` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-52 | `0x02025108` | `0x020250FC` | `blx r3` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-53 | `0x0202519C` | `0x02025190` | `blx r3` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-54 | `0x02026038` | `0x02026030` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-55 | `0x020278B4` | `0x020278A4` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-56 | `0x0202791C` | `0x02027918` | `blx r5` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-57 | `0x02027CD8` | `0x02027CC4` | `blx r1` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |
| BL-58 | `0x020361F4` | `0x020361F4` | `blx r0` | Runtime | Run M1.8 with dispatch-miss logging; seed only targets that actually miss |

## DR: Data range tail

| ID | Range | Classification | Owner | Next action |
|---|---|---|---|---|
| DR-01 | `0x0203F890`..`0x0203FCF8` | Data (not yet marked). The next emitted function starts at `0x0203FCF8`; no function is emitted in this gap. | RE | Confirm no code references the gap, then extend the USA `DATA_RANGES` entry end to `0x0203FCF8`, or add a second range. Rerun and check collisions = 0. |

## RS: Relocation scan I/O wait loop

| ID | Site | Classification | Owner | Next action |
|---|---|---|---|---|
| RS-01 | `0x02021E80..0x02021ED4` | Scan-loop blocker, not code blocking. Polls I/O register `0x04000180` forever in the sealed scan bus. | RE/Build | Stop the scan cleanly on I/O wait loops and report the reason. If M1.8 boot misses a copied address, add a `[[code_copy]]` entry. |

## Appendix: resolved return shapes (not open)

| Kind | Count | Sites |
|---|---:|---|
| return | 9 | `0x0203FE48`, `0x0203FE78`, `0x0203FE8C`, `0x0203FEC4`, `0x020401AC`, `0x020405A0`, `0x020409F0`, `0x02042DEC`, `0x02044000` |
| stack_return | 2 | `0x01FFDFF4`, `0x01FFE034` |
| exception_return | 1 | `0x0201EBE8` |

These sites are returns or exception returns. They stay as runtime dispatch calls, but they do not need new code discovery.

## Verification status

- Static classification: done from the current generated ARM9 bank and audit logs.
- Next action owners: assigned above.
- Review with Runtime: **pending**.
- GitHub issues: **not filed**.
