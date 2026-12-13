"""Render a chord study to WAV, MIDI and MusicXML with the same voicing."""
import argparse
import math
import re
import struct
import wave
from pathlib import Path

STEPS = "C D EF G A B"
QUALITY = {"": [0,4,7], "m": [0,3,7], "7": [0,4,7,10], "maj7": [0,4,7,11],
           "m7": [0,3,7,10], "sus4": [0,5,7], "dim": [0,3,6]}


def chord(symbol):
    m = re.fullmatch("([A-G])([#b]?)(maj7|m7|m|7|sus4|dim)?", symbol)
    if not m:
        raise argparse.ArgumentTypeError("Unsupported chord " + symbol)
    root, accidental, quality = m.groups()
    note = 60 + STEPS.index(root) + {"":0, "#":1, "b":-1}[accidental]
    return [note + n for n in QUALITY[quality or ""]]


def render(prefix, chords, bpm, tone, echo):
    paths = [Path(prefix + ext) for ext in (".wav", ".mid", ".musicxml")]
    if any(p.exists() or p.is_symlink() for p in paths):
        raise ValueError("Choose an unused prefix")
    rate = 22050
    n = round(rate * 240 / bpm)
    midi = bytearray(b"\x00\xff\x51\x03" + round(60000000/bpm).to_bytes(3, "big"))
    xml = ['<score-partwise version="4.0"><part-list><score-part id="P1"><part-name>Study</part-name></score-part></part-list><part id="P1">']
    with wave.open(str(paths[0]), "wb") as out:
        out.setparams((1, 2, rate, 0, "NONE", ""))
        delay = [0.0] * round(n / 8)
        for bar, notes in enumerate(chords, 1):
            xml.append(f'<measure number="{bar}">')
            if bar == 1:
                xml.append(f'<attributes><divisions>1</divisions><time><beats>4</beats><beat-type>4</beat-type></time><clef><sign>G</sign><line>2</line></clef></attributes><direction><sound tempo="{bpm}"/></direction>')
            for i, note in enumerate(notes):
                midi.extend([0, 144, note, 72])
                pitch = note % 12
                step = STEPS[pitch]
                alter = ""
                if step == " ":
                    step, alter = STEPS[pitch-1], "<alter>1</alter>"
                xml.append("<note>" + ("<chord/>" if i else "") +
                           f"<pitch><step>{step}</step>{alter}<octave>{note//12-1}</octave></pitch><duration>4</duration><type>whole</type></note>")
            xml.append("</measure>")
            midi.extend([131, 0])  # 384 ticks, 96 per beat
            for i, note in enumerate(notes):
                if i:
                    midi.append(0)
                midi.extend([128, note, 0])
            freqs = [math.tau * 440 * 2**((x-69)/12) / rate for x in notes]
            buf = bytearray()
            for i in range(n):
                env = min(1, i/220, (n-i)/660)
                if tone == "pluck":
                    env *= math.exp(-4*i/rate)
                if tone == "pad":
                    env *= min(1, i/6600)
                signal = sum(math.sin(i*f) + (0 if tone == "sine" else .25*math.sin(2*i*f))
                             for f in freqs) * env / len(notes)
                j = i % len(delay)
                signal += echo * delay[j]
                delay[j] = signal
                buf.extend(struct.pack("<h", int(10000*signal)))
            out.writeframes(buf)
    midi.extend([0,255,47,0])
    paths[1].write_bytes(b"MThd" + struct.pack(">IHHH",6,0,1,96) + b"MTrk" +
                         struct.pack(">I",len(midi)) + midi)
    paths[2].write_text("".join(xml) + "</part></score-partwise>", encoding="utf8")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("prefix")
    p.add_argument("chords", nargs="+", type=chord)
    p.add_argument("--bpm", type=int, default=100)
    p.add_argument("--tone", choices=["pluck","pad","sine"], default="sine")
    p.add_argument("--echo", action="store_true")
    a = p.parse_args()
    if not 30 <= a.bpm <= 300:
        p.error("BPM must be 30–300")
    try:
        render(a.prefix, a.chords, a.bpm, a.tone, .35 if a.echo else 0)
    except (ValueError, OSError) as e:
        p.error(str(e))
