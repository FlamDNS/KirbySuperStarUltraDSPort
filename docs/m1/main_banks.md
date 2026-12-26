# M1.4 Main code banks (USA)

Task: M1.4 (Build the main code banks), owner RE with Build.
Status: **Done for the USA ROM. Europe ROM not provided.**

- ROM: `Kirby Super Star Ultra (USA).nds`, SHA-1 `0bec02a27800da1194a48bc92e35de8edee02aee`, game code `YKWE`.
- Tool: `tools/prepare_kirby_recomp.py` with `nds_recompile` built from the pinned ndsrecomp v0.6.12 source.
- Compiler host: portable w64devkit in the system temp folder (GCC, CMake, Unix Makefiles). The binary is not committed.
- Output stays outside Git: `kirby-ssu-private/work/prepare/` (ARM9/ARM7 binaries, TOML configs, generated C banks).
- The script now accepts both tested ROMs: USA (`YKWE`, SHA-1 `0bec02a2...`) and Europe (`YKWP`, SHA-1 `ee9243bb...`). Both must match their pinned SHA-1.

## Results

| Item | ARM9 | ARM7 |
|---|---|---|
| Load address | `0x02000000` | `0x02380000` |
| Entry point | `0x02000800` | `0x02380000` |
| Size (bytes) | 291,320 | 159,528 |
| Image SHA-1 | `ad01c3564cea43374e86823b5d6aa27e8316f0c5` | `ed0a8537764bd0205b7f9803f4eace056cd80087` |
| Functions found | 2,987 (ARM 2,983, Thumb 4) | 1,414 (ARM 1,406, Thumb 8) |
| Indirect sites | 2,561 | 907 |
| Indirect outcomes | 65 resolved, 8 known-unreachable, 275 unknown | 18 resolved, 32 unknown |
| Undefined encodings | 1 distinct ARM value (`0x3C97AA34`, 70 times) | 0 |
| Emitted C bank | `generated_arm9/` (24 MB) | `generated_arm7/` (11 MB) |

## Warnings and open items

- ARM9 relocation scan stopped at the step cap: `steps=4194304 stop=step-cap`, with 12 unmatched regions and 12 unmapped reads. Some code copies may be missed.
- ARM9 has 275 unknown indirect targets. The audit groups 8 unreachable indirect sites at `0xE0D40000..0xE0D50000` (undeclared alias candidates).
- ARM9 has one undefined encoding value (`0x3C97AA34`, distinct ARM count 1 in the main audit; also seen in overlay logs). It must be reviewed before code generation is trusted.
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
- All 15 tool unit tests pass, including the new USA game-code test.
- No generated bank is committed.
- Pending: run the same script on the European ROM.
