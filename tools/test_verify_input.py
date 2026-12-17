import json
from pathlib import Path
import tempfile
import unittest

from verify_input import verify


class InputTests(unittest.TestCase):
    def test_inventory(self):
        rows = json.loads(Path(__file__).with_name("public_inputs.json").read_text())
        self.assertTrue(rows)
        self.assertEqual(len(rows), len({(r["task"], r["name"]) for r in rows}))
        for r in rows:
            self.assertRegex(r["sha256"], "^[0-9a-f]{64}$")
            self.assertGreater(r["size"], 0)
            if "md5" in r:
                self.assertRegex(r["md5"], "^md5:[0-9a-f]{32}$")

    def test_integrity(self):
        pin = dict(size=3, md5="md5:900150983cd24fb0d6963f7d28e17f72",
                   sha256="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "opaque"
            f.write_bytes(b"abc")
            self.assertEqual(verify(f, pin), pin["sha256"])
            link = f.with_name("link")
            link.symlink_to(f)
            with self.assertRaises(ValueError):
                verify(link, pin)
            for changed in [dict(size=4), dict(sha256="0"*64), dict(md5="md5:"+"0"*32)]:
                with self.assertRaises(ValueError):
                    verify(f, {**pin, **changed})
            f.write_bytes(b"abd")
            with self.assertRaises(ValueError):
                verify(f, pin)
