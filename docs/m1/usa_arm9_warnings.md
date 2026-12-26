# USA ARM9 main-bank warning investigation

Date: 2026-12-26. ROM: USA, SHA-1 `0bec02a27800da1194a48bc92e35de8edee02aee`.
This checks the three warnings from `main_banks.md`.

## Update: data range applied

The data range is now in the USA ARM9 config (`tools/prepare_kirby_recomp.py`, `DATA_RANGES["YKWE"]`): `start = 0x0203D990`, `end = 0x0203F890` (end exclusive). A full rerun and an audit rerun gave:

| Check | Before | After |
|---|---:|---:|
| ARM9 functions found | 2,987 | 2,917 (-70) |
| Audit undefined word | `0x3C97AA34` x70 | 0 words |
| Unknown indirect report lines | 275 | 206 |
| Unique unknown indirect sites | 165 | 105 (0 inside the data range) |
| False `andeq` indirect sites | 60 | 0 |
| Data-range collisions | - | 0 |

Generated code no longer refers to `0x0203F890`. Later fix: 31 `addls pc` switch tables now have all 153 table entry addresses in the dispatch table and are closed. The remaining open sites are 2 computed `add pc` entries, 6 `bx`, 1 computed `mov pc`, 62 `blx`, plus 12 return shapes and the relocation scan loop. See `open_items.md`.

## Answer

None of the three warnings stops the C bank from being generated. The prepare script exits with code 0, the bank validates against live bytes, and each warning has a specific cause:

| Warning | Blocks generation? | Blocks correct runtime? | Action |
|---|---|---|---|
| Undefined encoding `0x3C97AA34` | No | No | Mark the data region as data. Do not change the decoder. |
| Relocation scan step cap | No | Maybe (missing copies) | Stop the scan on I/O waits. Do not raise the cap. |
| 275 unknown indirect sites | No | Yes, if a target is missing at run time | Remove data false positives, declare jump tables, then resolve real misses at run time. |

## 1. Undefined encoding `0x3C97AA34`

- The word occurs **once** in the ARM9 image, at `0x0203F890` only. It sits in mixed data (near a table and the ASCII bytes `abc`), not in code.
- The word is not emitted as an instruction. No emitted instruction comment in `generated_arm9` is at `0x0203F890`, and the code stops at `0x0203F87C..0x0203F890` before it.
- The audit count `x70` comes from 70 overlapping functions that the finder placed in the data region `0x0203D990..0x0203F87C`. Each linear audit walk runs into the same word at `0x0203F890`. An instrumented audit showed all 70 reports have the same PC `0x0203F890`.
- 60 of the "unknown indirect" sites are in the same data region.

Action: confirm the data blob boundaries in M1.7 and add a `data_range` (or `exclude_func`) for it. This removes the `x70` artifact and the 60 false indirect sites. No ARMv5 decoder work is needed for this word.

## 2. Relocation scan step cap

The scan is not slow. It is stuck in an infinite hardware wait loop.

- With the original 4,194,304-step cap and with a test cap of 67,108,864 steps, the scan stops at the same PC `0x02021EC8`, with the same 15 regions, 3 matched, 12 unmatched, and the same 4 copies.
- The loop is `0x02021E80..0x02021ED4`. It reads and polls the I/O register at `0x04000180` (`ldrh` from a pointer loaded from `0x02021EFC`), then branches back. The scan bus does not model I/O, so every read returns 0 and the loop never exits.
- The scan does find these copies before the loop: `0x0203FCE0 -> 0x01FF8000` (0x64C0), `0x0203F7EC -> 0x02060680` (0x40), `0x0203F7EC -> 0x02062308` (0x40), `0x020461A0 -> 0x027E0000` (0x1028).

Risk: any relocation made after this hardware wait is not found. This can show up as a runtime dispatch miss at a copied address.

Action: do not raise the cap. Make the scan stop with a clear reason on unmapped hardware reads or repeated polling PCs (for example detect a short PC loop with no new shadow writes). If the runtime later jumps to an undiscovered copy, add it as a `[[code_copy]]` entry. Confirm with the M1.8 boot trace.

## 3. 275 unknown indirect sites

- 275 is report lines, not sites. Some sites are walked more than once. There are **165 unique sites** (`NDSRECOMP_INDIRECT_REPORT=1`).
- All are emitted with normal runtime dispatch. The risk is at run time: `runtime_dispatch_miss` logs the miss and calls `nds_halt("dispatch miss")`. There is no interpreter fallback.

| Kind | Unique sites | Notes |
|---|---:|---|
| `andeq/andeqs pc, rN, #imm` | 60 | All condition EQ and all inside the data region `0x0203E138..0x0203F878`. False positives from data decoded as code. |
| `mov pc, lr` (various conditions) | 9 | Return shape. Benign. |
| `subs pc, lr, #4` | 1 | Exception return shape. Benign. |
| `ldr pc, [sp], #4` (in relocated copy) | 2 | Stack-pop return shape. Likely benign. |
| `blx rN` | 58 | Real indirect calls through registers or function pointers. |
| `addls/add pc, pc, rX, lsl #2` | 28 | PC-relative switch jump tables (27 LS, 1 AL). `auto_jump_tables=0`, so the targets were not seeded from these tables. |
| `bx rN` | 6 | 5 in the relocated copy, 1 in the main image. |
| `mov pc, r6` | 1 | Computed jump. |

After removing the 60 data false positives and the 12 return shapes, **93 unique sites** remain open: 58 `blx`, 28 jump-table dispatches, 6 `bx`, 1 `mov pc, r6`.

The 28 jump tables are the highest risk because their case bodies may not be in the dispatch table. The 58 `blx` calls depend on pointers filled at run time; a target is safe only if it was seeded by another path.

Action:
1. Mark the data region as data first. This shrinks the counter and removes the false warnings.
2. In M1.7, declare the 28 PC-relative jump tables in the bank config, or add auto-detection for the `add pc, pc, rX, lsl #2` pattern and seed each case target.
3. In M1.8, run with dispatch-miss logging enabled. Each real miss reports the target and a ready `[[entry_point]]` block. Add entries only for confirmed targets, or extend pointer-seed discovery.

## Evidence

- `kirby-ssu-private/work/prepare/indirect_report.log` (report from the pinned recompiler).
- `kirby-ssu-private/work/investigate_arm9.out` and `.err` (instrumented private copy, 64M-step cap, undefined-PC logging).
- Raw word location and emitted-PC check: `kirby-ssu-private/work/analyze_undef.py`.
