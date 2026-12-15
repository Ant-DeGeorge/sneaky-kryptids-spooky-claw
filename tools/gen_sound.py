#!/usr/bin/env python3
"""Music data generator for Spooky Claw.

Songs are written as note-name strings and compiled to (note, frames) byte
pairs.  Note byte 0 = rest, 0xFF = end of track.

Main theme: "In the Hall of the Mountain King" (Edvard Grieg, 1875 - public
domain), arranged in A minor.

Harvest theme (Thanksgiving world): an original G major barn-dance waltz in 3/4.
Christmas theme (North Pole world): the Jingle Bells chorus (Pierpont, 1857, public domain).
"""
import os, re

OUT = os.path.join(os.path.dirname(__file__), "..", "src", "sound_data.c")
NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
LOW_OCT, HIGH_OCT = 1, 7

def note_index(n):  # 1-based index from C1
    m = re.fullmatch(r"([A-G]#?)(\d)", n)
    return NAMES.index(m.group(1)) + (int(m.group(2)) - LOW_OCT) * 12 + 1

def freq(i):
    semis_from_a4 = (i - 1) + LOW_OCT * 12 - (4 * 12 + 9)
    return 440.0 * 2 ** (semis_from_a4 / 12)

N_NOTES = (HIGH_OCT - LOW_OCT + 1) * 12
sq = [0] + [max(0, min(2047, round(2048 - 131072 / freq(i)))) for i in range(1, N_NOTES + 1)]
wv = [0] + [max(0, min(2047, round(2048 - 65536 / freq(i)))) for i in range(1, N_NOTES + 1)]

def track(s, tick):
    out = []
    for tok in s.split():
        if ':' in tok: n, d = tok.split(':'); d = int(d)
        else: n, d = tok, 1
        out += [0 if n == 'R' else note_index(n), d * tick]
    return out

def pizz(s, tick):
    """Bass: every note becomes a one-tick pluck followed by a one-tick rest."""
    out = []
    for tok in s.split():
        out += [note_index(tok), tick, 0, tick]
    return out

# ----------------------------------------------------------------- main theme
T = 9  # frames per eighth note
A1 = "A3 B3 C4 D4 E4 C4 E4:2  D#4 B3 D#4:2 D4 A#3 D4:2  A3 B3 C4 D4 E4 C4 E4 A4  G4 E4 C4 E4 G4:4"
A2 = "A3 B3 C4 D4 E4 C4 E4:2  D#4 B3 D#4:2 D4 A#3 D4:2  A3 B3 C4 D4 E4 C4 E4 A4  G4 E4 C4 E4 A4:4"
B1 = "E4 F#4 G#4 A4 B4 G#4 B4:2  C5 G#4 C5:2 B4 G#4 B4:2  E4 F#4 G#4 A4 B4 G#4 B4 E5  D5 B4 G#4 B4 D5:4"
melody = track(A1 + " " + A2 + " " + B1 + " " + A2, T)
BA = "A2 E2 A2 E2  B2 F#2 A#2 F2  A2 E2 A2 E2  E2 B2 E2 E2"
BB = "E2 B2 E2 B2  C3 G#2 B2 G#2  E2 B2 E2 B2  B2 F#2 B2 E2"
bass = pizz(BA + " " + BA + " " + BB + " " + BA, T)

# ----------------------------------------------------------------- fanfares
F = 6
fan_mel = track("G4 C5 E5 G5:2 E5 G5:5 R:2", F)
fan_bas = pizz("C3 G2 C3 E3 C3", F)
PT = 7
party_mel = track("C5 E5 G5 C6:2 G5 C6:4  A4 C5 F5 A5:2 F5 A5:4  G4 B4 D5 G5:2 D5 G5:2 B5:2  C6:2 G5:2 E5:2 C6:6 R:2", PT)
party_bas = pizz("C3 G2 C3 G2  F2 C3 F2 C3  G2 D3 G2 D3  C3 G2 E2 C3", PT)
title_jingle = track("E5 G5 C6:3 R:1", 5)
LT = 14
lose_mel = track("G4:2 F#4:2 F4:2 E4:7 R:2", LT // 2 * 2)
lose_bas = pizz("C3 B2 A#2 A2", LT)
clear_mel = track("C5 E5 G5 C6:2 R:1 G5 C6:3 R:1", 6)
clear_bas = pizz("C3 G2 C3 E3 G3 C3", 6)
ET = 8
end_mel = track("E5:2 G5:2 C6:2 B5 A5 G5:4 R:1 A5:2 B5:2 C6:3 D6 E6:5 R:2  C6 E6 G6:3 E6 C6 G5:4 R:1 A5 C6 E6:3 C6 A5 G5:6 R:2", ET)
end_bas = pizz("C3 G2 C3 G2 F2 C3 F2 C3 G2 D3 G2 D3 C3 G2 E2 C3 A2 E2 A2 E2 F2 C3 F2 C3 G2 D3 G2 D3 C3 G2 C3 C3", ET)

# ----------------------------------------------------------------- harvest theme (original; G major barn dance, 3/4)
HT = 8  # frames per eighth at tempo 8: bar = 48 frames
H1 = "G4:2 B4 D5:2 B4  C5:2 E5 D5:2 B4  A4:2 B4 C5 B4 A4  G4:2 A4 B4:3"
H2 = "G4:2 B4 D5:2 G5  E5:2 D5 C5:2 E5  D5 C5 B4 A4:2 F#4  G4:6"
H3 = "C5:2 C5 E5:2 C5  B4:2 B4 D5:2 B4  A4:2 A4 C5 B4 A4  B4:2 G4 D4:3"
H4 = "C5:2 E5 G5:2 E5  D5:2 B4 G4:2 B4  A4 B4 C5 D5:2 F#4  G4:3 R:3"
harvest_mel = track(" ".join([H1, H2, H3, H4, H1, H2]), HT)          # 24 bars, 144 eighths
HB1 = "G2 D3 B2  C3 G2 E3  D3 A2 F#2  G2 D3 G2"
HB2 = "G2 D3 B2  C3 G2 C3  D3 A2 D3  G2 D2 G2"
HB3 = "C3 G2 E2  G2 D3 B2  D3 A2 F#2  G2 D3 G2"
HB4 = "C3 E3 G2  G2 B2 D3  D3 F#2 A2  G2 D3 G2"
harvest_bas = pizz(" ".join([HB1, HB2, HB3, HB4, HB1, HB2]), HT)     # 72 plucks = 144 eighths (loops in sync)
assert sum(harvest_mel[1::2]) == sum(harvest_bas[1::2]) == 144 * HT

# ----------------------------------------------------------------- christmas theme: Jingle Bells chorus
# (James Lord Pierpont, 1857 - public domain), C major, 4/4, 8 eighths per bar
XT = 6  # frames per eighth at tempo 8: bar = 48 frames
J1 = "E5:2 E5:2 E5:4  E5:2 E5:2 E5:4  E5:2 G5:2 C5:3 D5:1  E5:8"
J2 = "F5:2 F5:2 F5:3 F5:1  F5:2 E5:2 E5:2 E5:1 E5:1"
J3 = "E5:2 D5:2 D5:2 E5:2  D5:4 G5:4"
J4 = "G5:2 G5:2 F5:2 D5:2  C5:6 R:2"
xmas_mel = track(" ".join([J1, J2, J3, J1, J2, J4]), XT)            # 16 bars, 128 eighths
XC = "C3 G2 E3 G2"; XF = "F2 C3 A2 C3"; XD = "D3 A2 F#3 A2"; XG = "G2 D3 B2 D3"
xmas_bas = pizz(" ".join([XC, XC, XC, XC, XF, XC, XD, XG, XC, XC, XC, XC, XF, XC, XG, XC]), XT)
assert sum(xmas_mel[1::2]) == sum(xmas_bas[1::2]) == 128 * XT

def c_arr(name, data, loop):
    data = data + [0xFF, 1 if loop else 0]
    s = f"const uint8_t {name}[{len(data)}] = {{\n"
    for i in range(0, len(data), 16):
        s += "  " + ",".join(str(b) for b in data[i:i+16]) + ",\n"
    return s + "};\n"

src = ["// AUTO-GENERATED by tools/gen_sound.py", "#include <stdint.h>", ""]
src.append(f"const uint16_t sq_freq[{len(sq)}] = {{" + ",".join(map(str, sq)) + "};")
src.append(f"const uint16_t wave_freq[{len(wv)}] = {{" + ",".join(map(str, wv)) + "};")
src.append(c_arr("mus_theme_mel", melody, True))
src.append(c_arr("mus_theme_bass", bass, True))
src.append(c_arr("mus_fanfare_mel", fan_mel, False))
src.append(c_arr("mus_fanfare_bass", fan_bas, False))
src.append(c_arr("mus_party_mel", party_mel, False))
src.append(c_arr("mus_party_bass", party_bas, False))
src.append(c_arr("mus_lose_mel", lose_mel, False))
src.append(c_arr("mus_lose_bass", lose_bas, False))
src.append(c_arr("mus_clear_mel", clear_mel, False))
src.append(c_arr("mus_clear_bass", clear_bas, False))
src.append(c_arr("mus_end_mel", end_mel, True))
src.append(c_arr("mus_end_bass", end_bas, True))
src.append(c_arr("mus_harvest_mel", harvest_mel, True))
src.append(c_arr("mus_harvest_bass", harvest_bas, True))
src.append(c_arr("mus_xmas_mel", xmas_mel, True))
src.append(c_arr("mus_xmas_bass", xmas_bas, True))
open(OUT, "w").write("\n".join(src))
print("theme length (frames):", sum(melody[1::2]), "bass:", sum(bass[1::2]))
print("harvest length (frames):", sum(harvest_mel[1::2]), "bass:", sum(harvest_bas[1::2]))
print("xmas length (frames):", sum(xmas_mel[1::2]), "bass:", sum(xmas_bas[1::2]))
