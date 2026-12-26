# M1.4 Main code banks (USA)

Task: M1.4 (Build the main code banks), owner RE with Build.
Status: **Done for the USA ROM. Europe ROM not provided.**

- ROM: `Kirby Super Star Ultra (USA).nds`, SHA-1 `0bec02a27800da1194a48bc92e35de8edee02aee`, game code `YKWE`.
- Tool: `tools/prepare_kirby_recomp.py` with `nds_recompile` built from the pinned ndsrecomp v0.6.12 source.
- Compiler host: portable w64devkit in the system temp folder (GCC, CMake, Unix Makefiles). The binary is not committed.
- Output stays outside Git: `kirby-ssu-private/work/prepare/` (ARM9/ARM7 binaries, TOML configs, generated C banks).
- The script now accepts both tested ROMs: USA (`YKWE`, SHA-1 `0bec02a2...`) and Europe (`YKWP`, SHA-1 `ee9243bb...`). Both must match their pinned SHA-1.
- The USA ARM9 config marks the data blob `0x0203D990..0x0203F890` and the data tail `0x0203F890..0x0203FCF8` as `[[data_range]]` entries. The Europe config has no data range yet.
- The USA ARM9 config adds 153 switch-table entry points (31 `addls pc` tables). See `open_items.md`.

## Results

| Item | ARM9 | ARM7 |
|---|---|---|
| Load address | `0x02000000` | `0x02380000` |
| Entry point | `0x02000800` | `0x02380000` |
| Size (bytes) | 291,320 | 159,528 |
| Image SHA-1 | `ad01c3564cea43374e86823b5d6aa27e8316f0c5` | `ed0a8537764bd0205b7f9803f4eace056cd80087` |
| Functions found | 3,741 (ARM 3,737, Thumb 4) | 1,414 (ARM 1,406, Thumb 8) |
| Indirect sites | 3,102 | 907 |
| Indirect outcomes | 77 resolved, 8 known-unreachable, 222 unknown lines (114 unique sites) | 18 resolved, 32 unknown |
| Undefined encodings | 0 | 0 |
| Emitted C bank | `generated_arm9/` (27 MB) | `generated_arm7/` (11 MB) |

## Warnings and open items

- ARM9 relocation scan stops at the step cap because startup code polls I/O register `0x04000180` forever in the sealed scan bus. Raising the cap to 64M steps gave the same result. Some later code copies may be missed. See `usa_arm9_warnings.md`.
- ARM9 has 222 unknown indirect report lines (114 unique sites): 31 switch-table index adds (`addls pc`, all 153 entry addresses and 102 case targets now in the dispatch table), 2 computed-entry `add pc`, 62 `blx`, 6 `bx`, 10 `mov pc`, 2 `ldr pc` and 1 `subs pc`. No data false positives remain.
- The earlier `0x3C97AA34` warning (`x70`, 70 overlapping data functions) and 60 false indirect `andeq` sites are gone after the first data range was added. Before: 2,987 functions, 275 unknown lines, 1 undefined word.
- After adding the switch-table entries and the data tail: 3,741 functions, 222 unknown lines, 0 undefined words, no collisions. Full rebuild exits with code 0.
- ARM7 relocation scan stopped when the PC left the module; 4 unmatched regions and 388 unmapped reads.

## Reproduce

From `kirby-ssu-port/`:

```sh
python3 tools/prepare_kirby_recomp.py "../kirby-ssu-private/roms/Kirby Super Star Ultra (USA).nds" \
  --recompiler "../kirby-ssu-private/work/ndsrecomp-build/nds_recompile.exe" \
  --out "../kirby-ssu-private/work/prepare"
```

## Verification

- The script exits with code 0 on the USA ROM.
- A full rerun into `kirby-ssu-private/work/prepare-rerun/` produced identical SHA-1 hashes for all 6 generated ARM9 and ARM7 C files.
- All 19 tool unit tests pass, including the USA game-code, data-range, switch-table and config tests.
- No generated bank is committed.
- Pending: run the same script on the European ROM.
