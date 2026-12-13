import os
import shutil
import audio
import tempfile
import unittest
import wave
from pathlib import Path
from types import SimpleNamespace
from xml.etree import ElementTree

import lab
import music


class Project(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(temp.name)
        self.call("init")

    def call(self, command, key="one", stage="", file=""):
        music.run(SimpleNamespace(command=command, id=key, title="봄", stage=stage,
                                  note="fixture decision", file=file))

    def test_project(self):
        with self.assertRaises(ValueError):
            self.call("init")
        self.call("track")
        with self.assertRaises(FileExistsError):
            self.call("track")
        with self.assertRaises(ValueError):
            self.call("track", "../bad")
        self.call("release")
        for kind in music.FIELDS:
            path = music.doc(kind, "one")
            content = path.read_text().replace("Tracks:", "Tracks: one")
            for f in music.FIELDS[kind]:
                content = content.replace(f + ":", f + ": verified")
            path.write_text(content)
        with self.assertRaises(ValueError):
            self.call("check")
        self.call("approve", "artist", "artist")
        self.call("approve", stage="plan")
        for stage in ("demo", "master", "cover"):
            path = Path("media") / stage
            path.write_bytes(b"fixture")
            self.call("version", stage=stage, file=str(path))
            self.call("approve", stage=stage)
        self.call("approve", stage="final")
        self.call("check")
        Path("media/master").write_bytes(b"changed")
        with self.assertRaises(ValueError):
            self.call("check")
        Path("media/master").write_bytes(b"fixture")
        Path("media/v2").write_bytes(b"demo2")
        self.call("version", stage="demo", file="media/v2")
        self.call("approve", stage="demo")
        self.assertFalse(music.valid("master", "one"))
        self.assertFalse(music.valid("final", "one"))

    def test_lab(self):
        lab.render("study", [lab.chord("C"), lab.chord("Bb7")], 120, "pad", .35)
        with wave.open("study.wav") as wav:
            self.assertEqual(wav.getnframes(), 88200)
        self.assertEqual(len(ElementTree.parse("study.musicxml").findall(".//note")), 7)
        data = Path("study.mid").read_bytes()
        self.assertEqual(int.from_bytes(data[18:22], "big"), len(data)-22)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg needed")
    def test_audio(self):
        lab.render("source", [lab.chord("Am7")] * 4, 120, "sine", 0)
        audio.process("convert", ["source.wav"], "copy.wav")
        audio.process("mix", ["source.wav", "copy.wav"], "mix.wav")
        output = audio.process("master", ["mix.wav"], "master.wav", -18, -2, 10)
        self.assertAlmostEqual(float(output["input_i"]), -18, delta=1)
        with self.assertRaises(ValueError):
            audio.process("convert", ["source.wav"], "copy.wav")


if __name__ == "__main__":
    unittest.main()
