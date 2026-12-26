import importlib.util
import struct
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "prepare_kirby_recomp", Path(__file__).with_name("prepare_kirby_recomp.py"))
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


class KirbyRecompPrepTests(unittest.TestCase):
    def make_rom(self):
        data = bytearray(0x1000)
        data[:12] = b"KIRBY USDX P"
        data[0x0C:0x10] = b"YKWP"
        struct.pack_into("<IIII", data, 0x20, 0x200, 0x02000000, 0x02000000, 0x100)
        struct.pack_into("<IIII", data, 0x30, 0x400, 0x02380000, 0x02380000, 0x100)
        struct.pack_into("<II", data, 0x50, 0, 0)
        return bytes(data)

    def test_reads_both_main_images_and_overlay_count(self):
        layout = module.parse_layout(self.make_rom())
        self.assertEqual(layout["game_code"], "YKWP")
        self.assertEqual(layout["sections"]["arm9"]["size"], 0x100)
        self.assertEqual(layout["sections"]["arm7"]["load"], 0x02380000)
        self.assertEqual(layout["arm9_overlay_count"], 0)

    def test_accepts_usa_game_code(self):
        data = bytearray(self.make_rom())
        data[0x0C:0x10] = b"YKWE"
        layout = module.parse_layout(bytes(data))
        self.assertEqual(layout["game_code"], "YKWE")
        self.assertIn("YKWE", module.SUPPORTED_ROMS)
        self.assertIn("YKWP", module.SUPPORTED_ROMS)

    def test_rejects_other_game_code(self):
        data = bytearray(self.make_rom())
        data[0x0C:0x10] = b"ABCD"
        with self.assertRaises(ValueError):
            module.parse_layout(bytes(data))

    def test_rejects_section_outside_rom(self):
        data = bytearray(self.make_rom())
        struct.pack_into("<I", data, 0x2C, 0x5000)
        with self.assertRaises(ValueError):
            module.parse_layout(bytes(data))

    def test_writes_identity_and_entry_to_toml(self):
        section = {"load": 0x02000000, "entry": 0x02000800,
                   "size": 0x1000, "sha1": "a" * 40}
        config = module.make_config("Kirby ARM9", "kirby_arm9", section)
        self.assertIn('sha1 = "' + "a" * 40 + '"', config)
        self.assertIn("entry_pc = 0x02000800", config)

    def test_writes_usa_data_range_to_arm9_config(self):
        section = {"load": 0x02000000, "entry": 0x02000800,
                   "size": 0x1000, "sha1": "a" * 40}
        ranges = module.DATA_RANGES["YKWE"]
        config = module.make_config("Kirby ARM9", "kirby_arm9", section, ranges)
        self.assertIn("[[data_range]]", config)
        self.assertIn("start = 0x0203D990", config)
        self.assertIn("end = 0x0203F890", config)
        self.assertIn("end = 0x0203FCF8", config)
        arm7 = module.make_config("Kirby ARM7", "kirby_arm7", section)
        self.assertNotIn("[[data_range]]", arm7)

    def test_scans_validated_switch_table_entries(self):
        base = 0x02000000
        data = bytearray(0x100)
        struct.pack_into("<I", data, 0x20, 0xE3510001)  # cmps r1, #1
        struct.pack_into("<I", data, 0x24, 0x908FF101)  # addls pc, pc, r1, lsl #2
        struct.pack_into("<I", data, 0x2C, 0xEA000001)  # branch stub
        struct.pack_into("<I", data, 0x30, 0xE8BD8010)  # return stub
        entries = module.scan_switch_table_entries(bytes(data), base, (0x02000024,))
        self.assertEqual(entries, [(0x0200002C, 0x02000024), (0x02000030, 0x02000024)])

    def test_rejects_switch_table_without_stub(self):
        base = 0x02000000
        data = bytearray(0x100)
        struct.pack_into("<I", data, 0x20, 0xE3510001)
        struct.pack_into("<I", data, 0x24, 0x908FF101)
        struct.pack_into("<I", data, 0x2C, 0xEA000001)
        struct.pack_into("<I", data, 0x30, 0x00000000)
        with self.assertRaises(ValueError):
            module.scan_switch_table_entries(bytes(data), base, (0x02000024,))

    def test_writes_switch_table_entry_points_to_toml(self):
        section = {"load": 0x02000000, "entry": 0x02000800,
                   "size": 0x1000, "sha1": "a" * 40}
        config = module.make_config("Kirby ARM9", "kirby_arm9", section, (),
                                    [(0x0200002C, "switch table stub for 0x02000024")])
        self.assertIn("name = \"kirby_arm9_swtab_0200002C\"", config)
        self.assertIn("switch table stub for 0x02000024", config)


if __name__ == "__main__":
    unittest.main()
