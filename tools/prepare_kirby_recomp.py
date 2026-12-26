#!/usr/bin/env python3
"""Extract and statically recompile the main ARM9/ARM7 images from Kirby USDX.

The ROM and generated C banks stay in the chosen local output directory. This
script does not build an Android runner or claim that the title is playable.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import struct
import subprocess
import sys
from pathlib import Path

SUPPORTED_ROMS = {
    "YKWE": "0bec02a27800da1194a48bc92e35de8edee02aee",  # USA
    "YKWP": "ee9243bb2fbf8d1b002a0a6686aca3eba28b9a34",  # Europe
}

# Known data blobs per game code: (start, end, note). End is exclusive.
# The USA blob was misread as 70 overlapping functions and contains the
# 0x3C97AA34 word flagged by the audit.
DATA_RANGES = {
    "YKWE": [
        (0x0203D990, 0x0203F890, "data blob: false code and 0x3C97AA34 data word"),
        (0x0203F890, 0x0203FCF8, "data tail up to the next function at 0x0203FCF8"),
    ],
}

# Unresolved PC-relative switch tables (addls pc, pc, rX, lsl #2). The table
# entry addresses hold branch or return stubs. The runtime jumps to an entry
# address, so every entry needs its own function entry in the bank.
SWITCH_TABLE_SITES = {
    "YKWE": (
        0x0200269C, 0x02002A7C, 0x02002B48, 0x02002CD8, 0x02002D48,
        0x02002EB0, 0x02009350, 0x0200BCC8, 0x0200BD14, 0x0200CAA8,
        0x0200CC08, 0x02010CE0, 0x02012E20, 0x02012E70, 0x02012EC0,
        0x02012F10, 0x0201308C, 0x020130DC, 0x0201312C, 0x020131EC,
        0x0201323C, 0x02013350, 0x02013464, 0x02013894, 0x02013F84,
        0x0201BC10, 0x0201CBE4, 0x0201F28C, 0x0201F370, 0x02021C0C,
        0x020221C8,
    ),
}


def parse_layout(rom: bytes) -> dict:
    if len(rom) < 0x200:
        raise ValueError("ROM demasiado pequeño para una cabecera NDS")
    title = rom[:12].split(b"\0", 1)[0].decode("ascii", "replace").strip()
    game_code = rom[0x0C:0x10].decode("ascii", "replace")
    if game_code not in SUPPORTED_ROMS:
        raise ValueError(
            f"Se esperaba uno de los códigos {', '.join(sorted(SUPPORTED_ROMS))}, recibido {game_code}"
        )

    sections = {}
    for name, offset in (("arm9", 0x20), ("arm7", 0x30)):
        rom_offset, entry, load, size = struct.unpack_from("<IIII", rom, offset)
        if size == 0 or rom_offset > len(rom) or size > len(rom) - rom_offset:
            raise ValueError(f"La sección {name.upper()} está fuera de la ROM")
        if entry < load or entry >= load + size:
            raise ValueError(f"El punto de entrada {name.upper()} no está dentro de su imagen")
        sections[name] = {
            "rom_offset": rom_offset, "entry": entry, "load": load, "size": size,
            "sha1": hashlib.sha1(rom[rom_offset:rom_offset + size]).hexdigest(),
        }

    overlay_offset, overlay_size = struct.unpack_from("<II", rom, 0x50)
    if overlay_size % 32 != 0:
        raise ValueError("La tabla de overlays ARM9 no tiene tamaño múltiplo de 32")
    if overlay_offset > len(rom) or overlay_size > len(rom) - overlay_offset:
        raise ValueError("La tabla de overlays ARM9 está fuera de la ROM")
    return {
        "title": title, "game_code": game_code,
        "rom_sha1": hashlib.sha1(rom).hexdigest(),
        "sections": sections, "arm9_overlay_count": overlay_size // 32,
    }


def scan_switch_table_entries(image: bytes, base: int, sites) -> list[tuple[int, int]]:
    """Return (entry address, site address) for each validated switch-table stub."""
    entries: list[tuple[int, int]] = []
    for site in sites:
        off = site - base
        if off < 0 or off + 4 > len(image):
            raise ValueError(f"Tabla de salto fuera de la imagen: 0x{site:08X}")
        word = struct.unpack_from("<I", image, off)[0]
        if (word & 0xFFFFFF00) != 0x908FF100:
            raise ValueError(f"No es addls pc, pc, rX, lsl #2: 0x{site:08X}")
        index_reg = word & 0xF
        bound = None
        for back in range(4, 33, 4):
            if off - back < 0:
                break
            prev = struct.unpack_from("<I", image, off - back)[0]
            if (prev & 0x0FF0F000) == 0x03500000 and ((prev >> 16) & 0xF) == index_reg:
                bound = prev & 0xFFF
                break
        if bound is None or bound > 64:
            raise ValueError(f"Sin límite cmp válido para la tabla en 0x{site:08X}")
        for k in range(bound + 1):
            entry = site + 8 + 4 * k
            entry_off = entry - base
            if entry_off < 0 or entry_off + 4 > len(image):
                raise ValueError(f"Entrada de tabla fuera de la imagen: 0x{entry:08X}")
            stub = struct.unpack_from("<I", image, entry_off)[0]
            if (stub >> 24) != 0xEA and stub not in (0xE8BD8010, 0xE8BD8000):
                raise ValueError(f"Entrada de tabla no es stub: 0x{entry:08X} = 0x{stub:08X}")
            entries.append((entry, site))
    return entries


def switch_table_entries(rom: bytes, layout: dict) -> list[tuple[int, int]]:
    sites = SWITCH_TABLE_SITES.get(layout["game_code"], ())
    if not sites:
        return []
    section = layout["sections"]["arm9"]
    image = rom[section["rom_offset"]:section["rom_offset"] + section["size"]]
    return scan_switch_table_entries(image, section["load"], sites)


def make_config(name: str, bank_id: str, section: dict, data_ranges=(),
                entry_points=()) -> str:
    config = (
        "[program]\n"
        f'name = "{name}"\n'
        f'id = "{bank_id}"\n'
        f'load_address = 0x{section["load"]:08X}\n'
        f'size = 0x{section["size"]:08X}\n'
        f'entry_pc = 0x{section["entry"]:08X}\n\n'
        "[identity]\n"
        f'sha1 = "{section["sha1"]}"\n\n'
        "[[entry_point]]\n"
        f'addr = 0x{section["entry"]:08X}\n'
        'mode = "arm"\n'
        f'name = "{bank_id}_entry"\n'
    )
    for addr, note in entry_points:
        config += (
            "\n[[entry_point]]\n"
            f"addr = 0x{addr:08X}\n"
            'mode = "arm"\n'
            f'name = "{bank_id}_swtab_{addr:08X}"\n'
            f'note = "{note}"\n'
        )
    for start, end, note in data_ranges:
        config += (
            "\n[[data_range]]\n"
            f"start = 0x{start:08X}\n"
            f"end = 0x{end:08X}\n"
            f'note = "{note}"\n'
        )
    return config


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rom", type=Path, help="ROM NDS local")
    parser.add_argument("--recompiler", type=Path, required=True,
                        help="ruta al ejecutable nds_recompile v0.6.12")
    parser.add_argument("--out", type=Path, required=True,
                        help="directorio local para imágenes y bancos generados")
    parser.add_argument("--audit-only", action="store_true",
                        help="audita ARM9/ARM7 sin emitir código C")
    parser.add_argument("--skip-reloc-scan", action="store_true",
                        help="desactiva el escaneo de copias de código; solo para pruebas rápidas")
    args = parser.parse_args()

    if not args.rom.is_file():
        parser.error(f"no existe la ROM: {args.rom}")
    if not args.recompiler.is_file():
        parser.error(f"no existe nds_recompile: {args.recompiler}")

    rom = args.rom.read_bytes()
    layout = parse_layout(rom)
    expected_sha1 = SUPPORTED_ROMS[layout["game_code"]]
    if layout["rom_sha1"] != expected_sha1:
        raise SystemExit(
            "SHA-1 de ROM distinto al objetivo probado. "
            f"Esperado {expected_sha1}, recibido {layout['rom_sha1']}"
        )

    args.out.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    if args.skip_reloc_scan:
        env["NDSRECOMP_NO_RELOC_SCAN"] = "1"

    print(f'ROM: {layout["title"]} ({layout["game_code"]})')
    print(f'SHA-1 ROM verificado: {layout["rom_sha1"]}')
    print(f'Overlays ARM9 en tabla: {layout["arm9_overlay_count"]} '
          "(no incluidos en estos dos bancos)")

    for name in ("arm9", "arm7"):
        section = layout["sections"][name]
        image = rom[section["rom_offset"]:section["rom_offset"] + section["size"]]
        binary_path = args.out / f"kirby_{name}.bin"
        config_path = args.out / f"kirby_{name}.toml"
        output_path = args.out / f"generated_{name}"
        binary_path.write_bytes(image)
        ranges = DATA_RANGES.get(layout["game_code"], ()) if name == "arm9" else ()
        table_entries = switch_table_entries(rom, layout) if name == "arm9" else []
        if table_entries:
            print(f"ARM9 switch-table entries added: {len(table_entries)}")
        entry_points = [
            (addr, f"switch table stub for 0x{site:08X}")
            for addr, site in table_entries
        ]
        config_path.write_text(
            make_config(f"Kirby Super Star Ultra {name.upper()}",
                        f"kirby_{name}", section, ranges, entry_points), encoding="utf-8"
        )
        print(f'{name.upper()}: load=0x{section["load"]:08X}, '
              f'entry=0x{section["entry"]:08X}, size={section["size"]}, '
              f'SHA-1={section["sha1"]}')

        command = [str(args.recompiler), "--config", str(config_path),
                   "--bin", str(binary_path)]
        if args.audit_only:
            command.append("--audit")
        else:
            output_path.mkdir(exist_ok=True)
            command += ["--out", str(output_path), "--bank", f"kirby_{name}",
                        "--validate-live-bytes"]
        subprocess.run(command, check=True, env=env)

    if not args.audit_only:
        print("Bancos ARM9/ARM7 emitidos localmente. Aún falta analizar los overlays "
              "e integrar el runtime Android.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
