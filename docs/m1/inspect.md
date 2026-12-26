# M1.3 ROM inspection report

Task: M1.3 (Inspect the ROMs), owner RE.
Status: **Done for the USA ROM. Europe ROM not provided.** Overlay count: 157.

Tool: `tools/nds_inspect.py` (read-only, header data only). Run date: 2026-12-26. Python 3.15.3. All 14 tool unit tests passed.

## Inputs

- `kirby-ssu-private/roms/Kirby Super Star Ultra (USA).nds`, 134,217,728 bytes.
- The file came from the user's ZIP and was extracted outside the fork Git repo.

## Inspection results

| Field | USA | Europe |
|---|---|---|
| File name | `Kirby Super Star Ultra (USA).nds` | not provided |
| Size (bytes) | 134,217,728 | |
| SHA-1 | `0bec02a27800da1194a48bc92e35de8edee02aee` | |
| SHA-256 | `b2573313a582c8dfaf2d93834a670c1ca8f389e5daa744e2dbe1a4ca903f3027` | |
| CRC32 | `dbac8944` | |
| Title | `KIRBY USDX E` | |
| Game code | `YKWE` | |
| Maker code | `01` | |
| ARM9 ROM offset | 16384 (`0x4000`) | |
| ARM9 entry | 33556480 (`0x02000800`) | |
| ARM9 load | 33554432 (`0x02000000`) | |
| ARM9 size | 291,320 | |
| ARM7 ROM offset | 5,699,584 (`0x56F800`) | |
| ARM7 entry | 37,224,448 (`0x02380000`) | |
| ARM7 load | 37,224,448 (`0x02380000`) | |
| ARM7 size | 159,528 | |
| Header CRC16 | 12669 (`0x317D`) | |
| Range check passed | yes, ARM9 and ARM7 | |
| Overlay count | 157 | |
| All-zero data overlay | overlay 145, 32 bytes | |

## ROM identity check

- The USA SHA-1 `0bec02a27800da1194a48bc92e35de8edee02aee` and CRC32 `dbac8944` match the known good USA dump listed by TASVideos and RetroAchievements.
- The `nds_inspect.py` SHA-256 matches the hash recorded by `kirby-ssu-private/record_hashes.mjs`.
- The title string `KIRBY USDX E` and game code `YKWE` are the values in the USA ROM header.

## Reference values from the upstream repo (Europe, not re-verified here)

These come from the upstream `README.md` and `PORT_ROADMAP.md`. They are for the European ROM only.

| Item | Value |
|---|---|
| Game code | `YKWP` |
| SHA-1 | `ee9243bb2fbf8d1b002a0a6686aca3eba28b9a34` |
| ARM9 load / entry / size | `0x02000000` / `0x02000800` / 298,904 |
| ARM7 load / entry / size | `0x02380000` / `0x02380000` / 160,048 |
| ARM9 overlays | 157 (overlay 145 is a 32-byte all-zero data block) |

## Next tasks

USA support is now added to the tools. The USA ROM matches its pinned SHA-1 and game code `YKWE`.

- M1.4 main banks: done for USA, see `main_banks.md`.
- M1.5 overlay extraction: done for USA, see `overlays.md`.
- M1.6 overlay audit: done for USA, see `overlay_audit.md`.

Still pending:

- Supply the European ROM, or keep this port USA-only and re-audit the Europe numbers later.
- A second person must rerun the inspector and confirm the table above.

## Commands run

```sh
python3 kirby-ssu-port/tools/nds_inspect.py "../kirby-ssu-private/roms/Kirby Super Star Ultra (USA).nds" --json
python3 -m unittest discover -s kirby-ssu-port/tools -p 'test_*.py' -v
bun kirby-ssu-private/record_hashes.mjs
```
