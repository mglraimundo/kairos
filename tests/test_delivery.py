"""Regression tests for exact main/Reel filenames and independent opt-outs."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "plugins/kairos/skills/kairos/scripts"))
from check_delivery import check_reel_opening, package_paths


class ReelOpening(unittest.TestCase):
    def test_black_leader_excludes_padding(self):
        try:
            import av
        except ImportError:
            self.skipTest("PyAV is optional")
        frame = av.VideoFrame(90, 160, "gray")
        plane = frame.planes[0]
        stride = plane.line_size
        plane.update((bytes(90) + bytes([255]) * (stride - 90)) * 160)
        with self.assertRaisesRegex(ValueError, "Reel starts on black"):
            check_reel_opening(frame)
        plane.update(bytes([100]) * plane.buffer_size)
        check_reel_opening(frame)


class DeliveryPaths(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name) / "kairos"
        self.folder.mkdir()
        self.main = self.folder / "case.v2.mp4"
        self.reel = self.folder / "case.v2_Reel.mp4"
        for suffix in (".fcpxml", ".wav", ".srt", ".mp4", ".md"):
            self.main.with_suffix(suffix).write_bytes(b"fixture")

    def test_exact_names(self):
        self.main.with_suffix(".png").write_bytes(b"fixture")
        self.reel.write_bytes(b"fixture")
        (self.folder / ".DS_Store").touch()
        paths = package_paths(self.folder)
        self.assertEqual(paths[".mp4"], self.main)
        self.assertEqual(paths["reel"], self.reel)
        (self.folder / "preview.mp4").write_bytes(b"extra")
        with self.assertRaisesRegex(ValueError, "Unexpected"):
            package_paths(self.folder)

    def test_legacy_and_opt_outs(self):
        self.assertEqual(len(package_paths(self.folder, reel=False, thumbnail=False)), 5)
        png = self.main.with_suffix(".png")
        png.write_bytes(b"fixture")
        self.assertEqual(len(package_paths(self.folder, reel=False)), 6)
        with self.assertRaisesRegex(ValueError, "_Reel.mp4"):
            package_paths(self.folder)
        png.unlink()
        self.reel.write_bytes(b"fixture")
        self.assertEqual(len(package_paths(self.folder, thumbnail=False)), 6)
        with self.assertRaisesRegex(ValueError, "png"):
            package_paths(self.folder)

    def test_incomplete_or_wrong_reel(self):
        self.main.with_suffix(".png").write_bytes(b"fixture")
        self.reel.touch()
        with self.assertRaisesRegex(ValueError, "_Reel.mp4"):
            package_paths(self.folder)
        self.reel.write_bytes(b"fixture")
        self.reel.rename(self.folder / "other_Reel.mp4")
        with self.assertRaisesRegex(ValueError, "_Reel.mp4"):
            package_paths(self.folder)


if __name__ == "__main__":
    unittest.main()
