"""Themed comedy tracks per design (owner 18 Dec: 'music must fit each joke').
Real sampled instruments: MIDI (midiutil) rendered with FluidSynth + FluidR3 GM soundfont,
sound effects synthesised in numpy. Melodies are public domain (Jingle Bells, Grieg,
Bizet Habanera, Wagner Bridal Chorus, Beethoven 5th, Greensleeves) or original.
Usage: python3 music3.py <theme> <reveal_s> <total_s> <out.wav>"""
import sys, os, subprocess, tempfile, wave
import numpy as np
from midiutil import MIDIFile
from scipy.signal import butter, sosfilt

SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'; SR = 44100
NM = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def P(s):
    if isinstance(s, int): return s
    n = NM[s[0]]; i = 1
    while s[i] in '#b': n += 1 if s[i] == '#' else -1; i += 1
    return 12 * (int(s[i:]) + 1) + n
hz = lambda p: 440 * 2 ** ((P(p) - 69) / 12)

class Song:
    def __init__(s, tempos, limit=None):
        s.tempos = tempos; s.m = MIDIFile(1, adjust_origin=False, deinterleave=False); s.limit = limit
        for b, bpm in tempos: s.m.addTempo(0, b, bpm)
    def t(s, beat):  # beat -> seconds
        sec = 0; tp = s.tempos
        for i, (b, bpm) in enumerate(tp):
            nb = tp[i + 1][0] if i + 1 < len(tp) else 1e9
            if beat <= nb: return sec + (beat - b) * 60 / bpm
            sec += (nb - b) * 60 / bpm
    def prog(s, ch, p, vol=100, bend=None):
        s.m.addProgramChange(0, ch, 0, p); s.m.addControllerEvent(0, ch, 0, 7, vol)
        if bend: s.m.makeRPNCall(0, ch, 0, 0, 0, bend, 0)
    def n(s, ch, p, b, d, v=90, force=False):
        if s.limit is not None and not force:
            if b >= s.limit - 1e-6: return
            d = min(d, s.limit - b)
        for q in (p if isinstance(p, (list, tuple)) else [p]):
            s.m.addNote(0, ch, P(q), b, d, int(max(1, min(127, v))))
    def seq(s, ch, b, notes, v=90, leg=0.92, oct=0):
        for p, d in notes:
            if p != 'r': s.n(ch, P(p) + 12 * oct, b, d * leg, v)
            b += d
        return b
    def cc(s, ch, b, c, val): s.m.addControllerEvent(0, ch, b, c, int(val))
    def bend(s, ch, b, val): s.m.addPitchWheelEvent(0, ch, b, int(val))
    def render(s, gain=0.55):
        d = tempfile.mkdtemp(); mid = f'{d}/a.mid'; wav = f'{d}/a.wav'
        with open(mid, 'wb') as f: s.m.writeFile(f)
        subprocess.run(['fluidsynth', '-ni', '-q', '-g', str(gain), '-r', str(SR), '-F', wav, SF, mid],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        with wave.open(wav) as w:
            a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        return a.reshape(-1, 2)

# ---------------- sound effects (mono numpy) ----------------
def env(n, a=0.005, r=0.1):
    e = np.ones(n); na = max(1, int(a * SR)); nr = max(1, min(n, int(r * SR)))
    e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e
def bp(x, lo, hi, o=4): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
rng = np.random.default_rng(7)
def sweep(f0, f1, dur, shape='sine', curve=1.0):
    n = int(dur * SR); x = np.linspace(0, 1, n) ** curve; f = f0 * (f1 / f0) ** x
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) if shape == 'sine' else np.sign(np.sin(ph)) * 0.6
def sleigh(dur=0.5, amp=0.5):
    n = int(dur * SR); out = np.zeros(n)
    for k in range(int(dur * 70)):
        i = int(rng.uniform(0, 0.75) * n); m = int(0.06 * SR); seg = np.zeros(m)
        for f in rng.uniform(4500, 9000, 3): seg += np.sin(2 * np.pi * f * np.arange(m) / SR)
        seg *= np.exp(-np.arange(m) / SR * 60) * rng.uniform(0.3, 1)
        out[i:i + m] += seg[:n - i]
    return hp(out, 3000) * amp / (np.abs(out).max() + 1e-9) * env(n, 0.01, 0.15)
def siren(dur=1.0, amp=0.4, f0=650, f1=1350, whoops=1):
    n = int(dur * SR); x = np.linspace(0, whoops, n); f = f0 + (f1 - f0) * np.abs(np.sin(np.pi * x))
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)
    return bp(s, 400, 5000, 2) * amp * env(n, 0.02, 0.2) / 1.5
def scratch(amp=0.6):
    out = []
    for f0, f1, d in ((300, 1400, 0.09), (1300, 250, 0.12), (250, 1100, 0.07), (1000, 150, 0.16)):
        n = int(d * SR); nz = rng.standard_normal(n); x = np.linspace(0, 1, n); f = f0 * (f1 / f0) ** x
        tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.5
        out.append((bp(nz, 300, 3000, 2) * 0.6 + tone) * env(n, 0.003, 0.02))
    s = np.concatenate(out); return s / np.abs(s).max() * amp
def gong(dur=2.5, amp=0.5, f=110):
    t = np.arange(int(dur * SR)) / SR; s = np.zeros_like(t)
    for k, (r, a, dec) in enumerate(((1, 1, 1.2), (1.48, .6, 1.6), (2.03, .5, 2.2), (2.74, .35, 2.8), (3.6, .25, 3.5), (4.9, .18, 4.5))):
        s += a * np.sin(2 * np.pi * f * r * t * (1 + 0.002 * np.sin(2 * np.pi * 3 * t))) * np.exp(-t * dec)
    s *= np.minimum(1, t / 0.02); return s / np.abs(s).max() * amp
def ring(dur=0.9, amp=0.35):
    t = np.arange(int(dur * SR)) / SR
    s = (np.sin(2 * np.pi * 440 * t) + np.sin(2 * np.pi * 480 * t)) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 20 * t)))
    return bp(s, 300, 3400, 2) * amp * env(len(t), 0.005, 0.05) / 2
def bell(f=1568, dur=1.2, amp=0.4):
    t = np.arange(int(dur * SR)) / SR
    s = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * d) for r, a, d in ((1, 1, 3), (2.76, .4, 6), (5.4, .2, 9)))
    return s * amp * np.minimum(1, t / 0.002)
def whip(amp=0.7):
    n = int(0.25 * SR); x = rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 25)
    s = hp(x, 1500) + 0.6 * sweep(2500, 300, 0.25) * np.exp(-np.arange(n) / SR * 18)
    pre = bp(rng.standard_normal(int(0.12 * SR)), 800, 4000) * np.linspace(0, 0.25, int(0.12 * SR))
    s = np.concatenate([pre, s]); return s / np.abs(s).max() * amp
def slide(f0, f1, dur, amp=0.35, vib=6):
    n = int(dur * SR); x = np.linspace(0, 1, n); f = f0 * (f1 / f0) ** x * (1 + 0.012 * np.sin(2 * np.pi * vib * x * dur))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.05 * rng.standard_normal(n)
    return lp(s, 6000) * amp * env(n, 0.03, 0.08)
def boom(amp=0.8, f=55, dur=1.2):
    t = np.arange(int(dur * SR)) / SR; f_ = f * (1 + 1.5 * np.exp(-t * 18))
    s = np.sin(2 * np.pi * np.cumsum(f_) / SR) * np.exp(-t * 3) + lp(rng.standard_normal(len(t)), 200) * np.exp(-t * 4) * 0.4
    return s / np.abs(s).max() * amp
def thunder(dur=2.4, amp=0.5):
    n = int(dur * SR); t = np.arange(n) / SR
    s = lp(rng.standard_normal(n), 300, 3) * (np.minimum(1, t / 0.05) * np.exp(-t * 1.6)) * (1 + 0.6 * np.sin(2 * np.pi * 3 * t))
    return s / np.abs(s).max() * amp
def modem(amp=0.3):
    parts = []
    for f, d in ((1270, .07), (2225, .05), (980, .06), (1650, .05), (2400, .04), (1180, .08)):
        t = np.arange(int(d * SR)) / SR; parts.append(np.sign(np.sin(2 * np.pi * f * t)) * 0.5 * env(len(t), 0.002, 0.01))
    nz = bp(rng.standard_normal(int(0.18 * SR)), 1000, 4000) * 0.5
    return np.concatenate(parts + [nz]) * amp
def bleep(fs, d=0.09, amp=0.3):
    out = []
    for f in fs:
        t = np.arange(int(d * SR)) / SR; out.append(np.sign(np.sin(2 * np.pi * f * t)) * env(len(t), 0.002, 0.02) * 0.5)
    return np.concatenate(out) * amp
def theremin(notes, s_t, amp=0.32):
    """notes = [(pitch, start_s, dur_s)] -> gliding sine lead with vibrato"""
    end = max(st + d for _, st, d in notes) + 0.3; n = int(end * SR); f = np.zeros(n); a = np.zeros(n)
    for i, (p, st, d) in enumerate(notes):
        i0 = int(st * SR); i1 = int((st + d) * SR); f[i0:i1] = hz(p); a[i0:i1] = 1
    idx = np.where(f > 1, np.arange(n), 0); np.maximum.accumulate(idx, out=idx); fz = f[idx]
    fz[fz < 1] = hz(notes[0][0]); fz = movavg(fz, int(0.07 * SR))
    t = np.arange(n) / SR; fz *= 1 + 0.018 * np.sin(2 * np.pi * 5.5 * t)
    ae = movavg(a, int(0.05 * SR))
    ph = 2 * np.pi * np.cumsum(fz) / SR; s = (np.sin(ph) + 0.12 * np.sin(2 * ph)) * ae
    return s * amp

def movavg(x, k):
    c = np.concatenate([[0], np.cumsum(x)]); i = np.arange(len(x)); lo = np.clip(i - k // 2, 0, len(x)); hi = np.clip(i + k // 2 + 1, 0, len(x))
    return (c[hi] - c[lo]) / (hi - lo)

class Mix:
    def __init__(s, tot): s.n = int(tot * SR); s.a = np.zeros((s.n, 2), np.float32)
    def add(s, x, t0=0.0, g=1.0, pan=0.0):
        i = int(t0 * SR)
        if i >= s.n: return
        if x.ndim == 1: x = np.stack([x * (1 - max(0, pan)), x * (1 + min(0, pan))], 1)
        m = min(len(x), s.n - i); s.a[i:i + m] += x[:m] * g
    def stutter(s, t0, seg, reps):  # glitch: repeat a short slice
        i = int(t0 * SR); m = int(seg * SR); sl = s.a[i:i + m].copy()
        for r in range(reps):
            j = i + r * m
            if j + m < s.n: s.a[j:j + m] = sl * (1 - 0.1 * r)
    def tapestop(s, t0, t1):
        i0, i1 = int(t0 * SR), int(t1 * SR); n = i1 - i0; rate = np.linspace(1, 0.05, n)
        pos = i0 + np.cumsum(rate); pos = np.clip(pos, 0, s.n - 1)
        for c in range(2): s.a[i0:i1, c] = np.interp(pos, np.arange(s.n), s.a[:, c]) * np.linspace(1, 0.2, n)
    def master(s, out):
        a = s.a.astype(np.float64)
        # leveller: lift quiet passages (tiptoe intros) so they still read on a phone speaker
        m = np.abs(a).mean(1); k = int(0.25 * SR)
        rms = np.sqrt(movavg(m ** 2, k)) + 1e-6
        ref = np.percentile(rms, 90); g = np.clip((ref / rms) ** 0.55, 0.8, 2.4)
        g = movavg(g, int(0.15 * SR)); a *= g[:, None]
        a = np.tanh(a / (np.percentile(np.abs(a), 99.7) + 1e-9) * 0.9) * 0.95
        a /= np.abs(a).max() + 1e-9; a *= 0.92
        f = int(0.12 * SR); a[-f:] *= np.linspace(1, 0, f)[:, None]
        with wave.open(out, 'wb') as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes((a * 32767).astype(np.int16).tobytes())

def phone_filter(x):
    y = np.stack([bp(x[:, c], 350, 3200, 3) for c in range(2)], 1)
    return np.tanh(y * 3) / 3 * 1.4

def bb_for(R, TOT, rb, bpm, ring=1.1, step=0.5):
    return rb + np.floor((TOT - ring - R) * bpm / 60 / step) * step

DR = 9  # drum channel

# ---------------- themes ----------------
def xmas(R, TOT):
    """SAME SHIT DIFFERENT YEAR: Jingle Bells (PD), comic oom-pah, full band on the reveal."""
    bpm = 60 * 16 / R; bb = bb_for(R, TOT, 16, bpm); S = Song([(0, bpm)], limit=bb)
    S.prog(0, 9, 110); S.prog(1, 71, 95); S.prog(2, 58, 110); S.prog(3, 45, 90); S.prog(4, 61, 115)
    S.prog(5, 56, 105); S.prog(6, 48, 80); S.prog(7, 8, 90)
    mel1 = [('E5', 1), ('E5', 1), ('E5', 2), ('E5', 1), ('E5', 1), ('E5', 2), ('E5', 1), ('G5', 1), ('C5', 1.5), ('D5', .5), ('E5', 4)]
    S.seq(0, 0, mel1, 88); S.seq(7, 0, mel1, 62, oct=-1); S.seq(1, 8, mel1[6:], 68, oct=-1)
    mel2 = [('F5', 1), ('F5', 1), ('F5', 1.5), ('F5', .5), ('F5', 1), ('E5', 1), ('E5', 1), ('E5', .5), ('E5', .5), ('G5', .5), ('G5', .5), ('F5', .5), ('D5', .5)]
    for ch, v, o in ((4, 120, -1), (5, 115, 0), (0, 95, 0), (1, 90, -1)): S.seq(ch, 16, mel2, v, oct=o)
    S.n(4, ['C4', 'E4', 'G4', 'C5'], 16, .6, 127, True); S.n(2, 'C2', 16, .6, 127, True); S.n(DR, 36, 16, .3, 127, True)
    harm = {0: 'C', 4: 'C', 8: 'C', 12: 'G', 16: 'F', 20: 'C', 24: 'G'}
    roots = {'C': ('C3', 'G2', ['E4', 'G4', 'C5']), 'F': ('F2', 'C3', ['F4', 'A4', 'C5']), 'G': ('G2', 'D3', ['F4', 'G4', 'B4'])}
    for b0, c in harm.items():
        r1, r2, chd = roots[c]
        for k in range(4):
            b = b0 + k; S.n(2, r1 if k % 2 == 0 else r2, b, .45, 100)
            S.n(3, chd, b + .5, .3, 70 if b < 16 else 85)
            if b >= 16: S.n(6, chd, b, .9, 70)
    for b in np.arange(16, bb, 1):  # drums after the reveal
        S.n(DR, 36 if b % 2 == 0 else 38, b, .2, 95); S.n(DR, 42, b + .5, .1, 60)
    S.n(DR, 49, 16, 2, 115, True); S.n(DR, 57, bb, 2, 120, True)
    for ch, p, v in ((4, ['C4', 'E4', 'G4', 'C5'], 120), (6, ['C4', 'E4', 'G4', 'C5'], 100), (2, 'C2', 120), (0, 'C6', 110), (5, 'C5', 110)):
        S.n(ch, p, bb, 1.4, v, True)
    S.n(DR, 36, bb, .5, 120, True)
    M = Mix(TOT); M.add(S.render())
    M.add(sleigh(0.7, 0.6), 0); M.add(slide(500, 1600, S.t(16) - S.t(15), .3), S.t(15))
    for b in np.arange(0, bb + 1, 1):
        M.add(sleigh(0.18, 0.22 if b < 16 else 0.32), S.t(b))
    M.add(boom(.9, 50), S.t(16)); M.add(sleigh(1.0, 0.8), S.t(16)); M.add(bell(2093, 1.2, .35), S.t(16))
    M.add(sleigh(1.2, 0.6), S.t(bb)); return M

def crime(R, TOT):
    """EVERYTHING I WANT IS ILLEGAL: tiptoe Grieg 'Mountain King' (PD) -> siren -> chase at double speed."""
    b1 = 60 * 8 / R; b2 = b1 * 2; bb = bb_for(R, TOT, 8, b2, 1.0, 1); S = Song([(0, b1), (8, b2)], limit=bb)
    S.prog(0, 45, 105); S.prog(1, 70, 100); S.prog(2, 61, 120); S.prog(3, 48, 100); S.prog(4, 47, 110); S.prog(5, 32, 110); S.prog(6, 56, 100)
    A = [('A3', .5), ('B3', .5), ('C4', .5), ('D4', .5), ('E4', .5), ('C4', .5), ('E4', 1), ('D#4', .5), ('B3', .5), ('D#4', 1), ('D4', .5), ('Bb3', .5), ('D4', 1)]
    B = [('A3', .5), ('B3', .5), ('C4', .5), ('D4', .5), ('E4', .5), ('C4', .5), ('E4', .5), ('A4', .5), ('G4', .5), ('E4', .5), ('C4', .5), ('E4', .5), ('G4', 2)]
    S.seq(0, 0, A, 95, leg=.35); S.seq(1, 0, A, 80, leg=.4, oct=-1)
    for b in range(8): S.n(DR, 77 if b % 2 else 76, b, .1, 70 + b * 4); S.n(4, 'A2' if b % 2 == 0 else 'E2', b, .3, 60 + b * 5)
    for ch, v, o, leg in ((2, 115, 0, .8), (3, 100, 1, .85), (0, 100, 1, .5), (6, 100, 1, .7)):
        S.seq(ch, 8, B, v, leg, o); S.seq(ch, 16, A, v, leg, o + 1 if ch == 0 else o)
    for b in range(8, int(bb)):
        S.n(DR, 36, b, .2, 105); S.n(DR, 42, b + .5, .1, 70); S.n(5, 'A1' if (b // 2) % 2 == 0 else 'E2', b, .45, 110)
        if b % 2: S.n(DR, 38, b, .2, 100)
    for k in range(8): S.n(DR, 38, 7 + k / 8, .1, 60 + k * 8)
    S.n(DR, 49, 8, 2, 120, True)
    for ch, p, v in ((2, ['A2', 'E3', 'A3', 'C4'], 127), (3, ['A2', 'A3', 'C4', 'E4'], 115), (4, 'A2', 127), (5, 'A1', 127)):
        S.n(ch, p, bb, 1.5, v, True)
    S.n(DR, 49, bb, 2, 127, True); S.n(DR, 36, bb, .5, 127, True)
    M = Mix(TOT); M.add(S.render())
    M.add(siren(0.45, .35, whoops=0.5), 0.0)
    M.add(siren(1.6, .5, whoops=2), R - 0.05); M.add(boom(.6), R)
    M.add(siren(2.0, .18, whoops=2.5), S.t(bb) - 0.2); M.add(boom(.8, 45, 1.5), S.t(bb)); return M

def spooky(R, TOT):
    """BOOOOOBS: sexy ghost. Bizet Habanera (PD) on theremin over habanera bass + spooky organ, ghost choir on the reveal."""
    bpm = 60 * 6 / R; bb = bb_for(R, TOT, 6, bpm); S = Song([(0, bpm)], limit=bb)
    S.prog(0, 32, 115); S.prog(1, 19, 70); S.prog(2, 46, 95); S.prog(3, 52, 100); S.prog(4, 55, 90); S.prog(5, 48, 75)
    for b in np.arange(0, bb, 1):  # habanera bass: dotted 8th, 16th, 8th, 8th
        root, fifth = ('D2', 'A2') if (b // 2) % 2 == 0 else ('A1', 'E2')
        for off, p, v in ((0, root, 110), (.75, root, 80), (1 * .5 + .5, fifth, 95)):
            if off < 1: S.n(0, p, b + off, .22, v)
        S.n(DR, 75, b, .1, 70); S.n(DR, 75, b + .75, .1, 55); S.n(DR, 39 if b >= 6 else 75, b + .5, .1, 75)
    for b0 in np.arange(0, bb, 2):
        chd = ['D4', 'F4', 'A4'] if (b0 // 2) % 2 == 0 else ['C#4', 'E4', 'G4', 'A4']
        S.n(1, chd, b0, 1.9, 60 if b0 < 6 else 75)
        if b0 >= 6: S.n(5, chd, b0, 1.9, 70)
    for k, p in enumerate(['D4', 'F4', 'A4', 'D5', 'F5', 'A5', 'D6']): S.n(2, p, k * .08, 1.5, 80)
    S.n(3, ['D4', 'F4', 'Bb4', 'D5'], 6, 2.5, 115, True); S.n(4, ['Bb3', 'D4', 'F4'], 6, .5, 110, True); S.n(DR, 49, 6, 2, 110, True)
    S.n(1, ['D3', 'A3', 'D4', 'F4'], bb, 2, 110, True); S.n(3, ['D4', 'F4', 'A4'], bb, 1.5, 100, True); S.n(0, 'D2', bb, 1, 120, True)
    for k, p in enumerate(['A4', 'D5', 'F5', 'A5', 'D6']): S.n(2, p, bb + k * .06, 1.2, 90, True)
    M = Mix(TOT); M.add(S.render())
    t = S.t; mel = [('D5', 2, 1.5), ('C#5', 3.5, .5), ('C5', 4, 1), ('B4', 5, 1), ('Bb4', 6, 1), ('A4', 7, .5), ('A4', 7.5, .5),
        ('G4', 8, .5), ('A4', 8.5, .5), ('Bb4', 9, .5), ('A4', 9.5, .5), ('G4', 10, .5), ('F4', 10.5, .5), ('G4', 11, .5),
        ('A4', 11.5, .5), ('G4', 12, .5), ('F4', 12.5, .5), ('E4', 13, .5)]
    notes = [('D4', 0.0, 0.25), ('D5', 0.25, t(2) - 0.25)] + [(p, t(b), t(b + d) - t(b) - 0.02) for p, b, d in mel if b < bb]
    notes.append(('D5', t(bb), 1.0))
    M.add(theremin(notes, 0), 0, 1.0, -0.1); M.add(gong(2.5, .35, 98), R); M.add(boom(.5, 50), R); return M

def seduce(R, TOT):
    """DON'T SEND NUDES: cheesy 70s seduction slow-jam -> record scratch -> panic -> sad trombone (all original)."""
    b1 = 60 * 8 / R; b2 = b1 * 2; S = Song([(0, b1), (8, b2)])
    S.prog(0, 4, 95); S.prog(1, 33, 115); S.prog(2, 66, 110, bend=2); S.prog(3, 28, 85); S.prog(4, 27, 95, bend=12)
    S.prog(5, 13, 110); S.prog(6, 61, 115); S.prog(7, 57, 120, bend=2)
    for bar in (0, 4):
        for chd, b0 in ((['E3', 'G3', 'B3', 'D4', 'F#4'], bar), (['A3', 'C#4', 'F#4', 'G4'], bar + 2)):
            S.n(0, chd, b0, 1.9, 70)
        for off, p in ((0, 'E2'), (.75, 'E2'), (1.5, 'B2'), (2, 'A1'), (2.75, 'A1'), (3.25, 'C#2'), (3.5, 'E2')):
            S.n(1, p, bar + off, .3, 100)
        for b in range(4):
            S.n(DR, 36, bar + b, .2, 85 if b % 2 == 0 else 0); S.n(DR, 37, bar + b, .1, 85 if b % 2 else 0)
            for k in range(4): S.n(DR, 42, bar + b + k / 4, .05, 45 + 15 * (k == 2))
            S.n(3, ['E4', 'B4'], bar + b + .25, .1, 75); S.n(3, ['E4', 'B4'], bar + b + .75, .1, 70)
    # 'bow-chicka-wow-wow' guitar: two dips with pitch bend
    for b0 in (0, 4):
        for k in range(2):
            bt = b0 + 1.5 + k * .5; S.n(4, 'B3', bt, .45, 95)
            S.bend(4, bt, 0); S.bend(4, bt + .15, -1500); S.bend(4, bt + .4, 0)
    sax = [('r', 2), ('B4', 1.5), ('D5', .5), ('E5', 1), ('G5', 1), ('F#5', .75), ('E5', .25), ('D5', 1)]
    S.seq(2, 0, sax, 100, .95)
    # panic (double time): xylophone runs + brass stabs
    run = ['E5', 'F5', 'F#5', 'G5', 'G#5', 'A5', 'A#5', 'B5']
    for k in range(int((14 - 8.5) * 4)):
        b = 8.5 + k / 4; S.n(5, run[k % 8], b, .2, 100)
    for b in np.arange(8.5, 14, 1):
        S.n(6, ['E4', 'G4', 'Bb4'], b, .25, 110); S.n(1, 'E2', b, .3, 110); S.n(DR, 36, b, .2, 110); S.n(DR, 38, b + .5, .2, 100)
    trb = [('G3', 14, 1.3), ('F#3', 15.5, 1.3), ('F3', 17, 1.3), ('E3', 18.5, 3.4)]
    for p, b, d in trb: S.n(7, p, b, d, 115)
    for k in range(14): S.bend(7, 18.8 + k * .2, 600 if k % 2 else -600)
    S.bend(7, 18.8 + 14 * .2, 0)
    M = Mix(TOT); M.add(S.render())
    M.add(scratch(.8), R - 0.12); return M

def sitar(R, TOT):
    """COMMA SUTRA: sensual sitar + tabla (original), gong + cheeky slide whistle on the reveal."""
    bpm = 60 * 4 / R; bb = bb_for(R, TOT, 4, bpm); S = Song([(0, bpm)], limit=bb)
    S.prog(0, 104, 115, bend=2); S.prog(1, 104, 80); S.prog(2, 73, 100); S.prog(3, 32, 100); S.prog(4, 48, 70)
    for b in np.arange(0, bb, 1):  # tanpura-style drone
        for k, p in enumerate(['G2', 'C3', 'C3', 'C2']): S.n(1, p, b + k * .25, .9, 70)
    S.n(4, ['C3', 'G3', 'C4'], 0, bb, 60)
    # alaap: slow phrase with meend (bend) glides
    for p, b, d in (('G4', 0, .25), ('Ab4', .25, .25), ('B4', .5, .25), ('C5', .75, 1.25), ('Db5', 2, 1), ('C5', 3, .5), ('B4', 3.5, .5)):
        S.n(0, p, b, d, 105)
    S.bend(0, 2, 0); S.bend(0, 2.4, -4096); S.bend(0, 2.9, 0)
    fast = ['C5', 'Db5', 'E5', 'F5', 'G5', 'F5', 'E5', 'Db5', 'C5', 'B4', 'Ab4', 'B4', 'C5', 'E5', 'G5', 'Ab5',
            'G5', 'F5', 'E5', 'F5', 'E5', 'Db5', 'C5', 'B4']
    for k, p in enumerate(fast): S.n(0, p, 4.5 + k * .25, .24, 100 + 10 * (k % 4 == 0))
    S.seq(2, 5, [('G5', 1), ('Ab5', .5), ('G5', .5), ('E5', 1), ('C5', 1)], 90)
    tabla = [(60, 100), (62, 60), (63, 80), (62, 55), (61, 95), (62, 55), (60, 85), (64, 70)]
    for b in np.arange(0, bb, .5):
        k = int(b * 2) % 8; p, v = tabla[k]
        if b < 4 and k % 2: continue
        S.n(DR, p, b, .1, v * (0.7 if b < 4 else 1))
        if b >= 4: S.n(DR, 62, b + .25, .08, 50)
    for k in range(8): S.n(DR, 60 + k % 2, 3.5 + k / 16, .05, 70 + k * 5)
    for b in np.arange(4, bb, 1): S.n(3, 'C2', b, .4, 100); S.n(3, 'G2', b + .5, .3, 80)
    for k, p in enumerate(['C6', 'B5', 'Ab5', 'G5', 'F5', 'E5', 'Db5', 'C5']): S.n(0, p, bb - 1 + k / 8, .13, 100, True)
    S.n(0, 'C5', bb, 1.5, 120, True); S.n(4, ['C3', 'G3', 'C4', 'E4'], bb, 1.5, 100, True); S.n(3, 'C2', bb, 1, 120, True)
    S.n(DR, 61, bb, .3, 120, True)
    M = Mix(TOT); M.add(S.render())
    M.add(gong(3.0, .45, 82), 0); M.add(gong(3.0, .5, 110), R); M.add(slide(600, 1900, .35, .28), R - 0.3)
    M.add(gong(2.0, .35, 82), S.t(bb)); return M

def wedding(R, TOT):
    """I'M FRIENDLY, BUT MY WIFE ISN'T: Wagner Bridal Chorus (PD) on church organ -> doom sting -> march in minor."""
    bpm = 60 * 5 / R; bb = bb_for(R, TOT, 5, bpm); S = Song([(0, bpm)], limit=bb)
    S.prog(0, 19, 115); S.prog(1, 61, 120); S.prog(2, 47, 120); S.prog(3, 44, 100); S.prog(4, 52, 95)
    S.n(0, ['C3', 'G3', 'C4', 'E4', 'G4'], 0, 1, 100)
    S.seq(0, 1, [('G4', 1), ('C5', .75), ('C5', .25), ('C5', 2)], 105, .97)
    for b, chd in ((1, ['C3', 'E3', 'G3']), (3, ['C3', 'F3', 'A3'])): S.n(0, chd, b, 2, 80)
    for b, d, ch in ((5, .4, ['C3', 'Eb3', 'G3', 'C4']), (5.75, .4, ['C3', 'Eb3', 'G3', 'C4']), (6.5, 1.5, ['B2', 'D3', 'F3', 'Ab3'])):
        S.n(1, ch, b, d, 125); S.n(2, 'C2' if b < 6.5 else 'G1', b, d, 125); S.n(0, ['C2'] + ch, b, d, 110)
    for k in range(12): S.n(2, 'G1', 6.5 + k / 8, .1, 90 + k * 2)
    S.n(3, ['C3', 'G3', 'C4', 'Eb4'], 5, bb - 5, 90); S.n(4, ['C4', 'Eb4', 'G4'], 6.5, 2, 90)
    S.seq(0, 8, [('G4', .5), ('C5', .375), ('C5', .125), ('Eb5', 1)], 110, .95)
    S.n(DR, 49, 5, 2, 120, True)
    S.n(0, ['C2', 'C3', 'G3', 'C4', 'Eb4', 'G4'], bb, 2, 125, True); S.n(1, ['C3', 'Eb3', 'G3', 'C4'], bb, 1.2, 125, True)
    S.n(2, 'C2', bb, 1, 127, True); S.n(DR, 57, bb, 2, 115, True)
    M = Mix(TOT); M.add(S.render()); M.add(boom(.7, 45), R); M.add(thunder(2.5, .45), R + 0.05)
    M.add(boom(.8, 40, 1.5), S.t(bb)); M.add(thunder(2.0, .35), S.t(bb)); return M

def soap(R, TOT):
    """MY THERAPIST: soap-opera drama -> Beethoven 5th 'da-da-da-DUM' (PD) on the reveal -> gossipy pizzicato."""
    bpm = 60 * 8 / R; bb = bb_for(R, TOT, 8, bpm, 1.1, 1); S = Song([(0, bpm)], limit=bb)
    S.prog(0, 19, 110); S.prog(1, 44, 105); S.prog(2, 48, 120); S.prog(3, 61, 120); S.prog(4, 47, 120); S.prog(5, 45, 110); S.prog(6, 8, 85)
    for b, chd in ((0, ['C3', 'G3', 'C4', 'Eb4']), (1.5, ['C3', 'Ab3', 'C4', 'F4']), (3, ['B2', 'G3', 'B3', 'D4', 'F4'])):
        S.n(0, chd, b, 1.4, 110); S.n(4, 'C2' if b < 3 else 'G1', b, .5, 115)
    S.n(1, ['C4', 'Eb4', 'G4'], 0, 3, 70); S.n(1, ['B3', 'D4', 'F4', 'Ab4'], 3, 3.5, 70)
    for k in range(int(4 * 8)): S.cc(1, 3 + k / 8, 11, 60 + k * 2)
    for k in range(12): S.n(4, 'G1', 5 + k / 8, .1, 70 + k * 4)
    fate = [('G4', .5), ('G4', .5), ('G4', .5), ('Eb4', 2), ('r', .5), ('F4', .5), ('F4', .5), ('F4', .5), ('D4', 1.5)]
    for ch, o in ((2, 0), (2, -1), (3, -1), (0, -1)): S.seq(ch, 6.5, fate, 120, .9, o)
    S.n(4, 'C2', 8, 1.5, 127); S.n(4, 'G1', 12, 1.5, 120); S.n(DR, 49, 8, 2, 120, True)
    gossip = ['C5', 'Eb5', 'D5', 'C5', 'G4', 'C5', 'Eb5', 'G5', 'F5', 'Eb5', 'D5', 'B4']
    for k, p in enumerate(gossip):
        b = 13.5 + k * .25; S.n(5, p, b, .12, 100); S.n(6, P(p) + 12, b, .1, 70 if k % 2 == 0 else 0)
    S.n(5, 'C4', 13.5, .2, 100)
    for ch, p, v in ((2, ['C3', 'G3', 'C4', 'Eb4', 'G4'], 127), (3, ['C3', 'G3', 'C4', 'Eb4'], 125), (4, 'C2', 127), (0, ['C2', 'C3', 'G3', 'Eb4'], 115)):
        S.n(ch, p, bb, 1.4, v, True)
    S.n(DR, 57, bb, 2, 120, True)
    M = Mix(TOT); M.add(S.render()); M.add(boom(.5, 50), R); M.add(boom(.6, 45), S.t(bb)); return M

def phone(R, TOT):
    """TRUST THE PROCESS: phone ring -> Greensleeves (PD) as telephone hold music -> 'connected' ding -> full band."""
    bpm = 60 * 8 / R; bb = 17; S = Song([(0, bpm)]); H = Song([(0, bpm)], limit=8)
    for X in (S, H): X.prog(0, 8, 110); X.prog(1, 89, 70); X.prog(2, 33, 100)
    S.prog(3, 73, 110); S.prog(4, 48, 90); S.prog(5, 24, 100); S.prog(6, 6, 85)
    mel = [('A4', 1), ('C5', 2), ('D5', 1), ('E5', 1.5), ('F5', .5), ('E5', 1), ('D5', 2), ('B4', 1), ('G4', 1.5), ('A4', .5), ('B4', 1), ('C5', 2), ('A4', 1)]
    H.seq(0, 1, mel[:6], 100, .95); H.n(1, ['A3', 'C4', 'E4'], 2, 3, 70); H.n(1, ['C4', 'E4', 'G4'], 5, 3, 70)
    for b, p in ((2, 'A2'), (5, 'C3')): H.n(2, p, b, 2.8, 80)
    S.seq(3, 8, mel[6:], 110, .95); S.seq(0, 8, mel[6:], 90, .9, 1)
    chords = {8: (['G3', 'B3', 'D4'], 'G2'), 11: (['E3', 'G3', 'B3'], 'E2'), 14: (['F3', 'A3', 'C4'], 'F2'), 16: (['E3', 'G#3', 'B3'], 'E2')}
    for b0, (chd, root) in chords.items():
        L = 3 if b0 < 16 else 1
        for k in range(L):
            S.n(2, root if k == 0 else P(root) + 7, b0 + k, .8, 110)
            S.n(5, chd, b0 + k + (0 if k == 0 else 0), .4, 75 + 20 * (k == 0)); S.n(6, [P(x) + 12 for x in chd], b0 + k + .5, .3, 60)
            S.n(DR, 36 if k == 0 else 42, b0 + k, .1, 100 if k == 0 else 65); S.n(DR, 54, b0 + k + .5, .1, 55)
        S.n(4, chd, b0, L - .05, 85)
    S.n(3, 'A5', bb, 1.8, 115); S.n(0, 'A5', bb, 1.8, 100); S.n(4, ['A3', 'C4', 'E4', 'A4'], bb, 1.8, 105)
    S.n(2, 'A2', bb, 1.5, 120); S.n(5, ['A3', 'C4', 'E4', 'A4'], bb, 1.2, 110); S.n(DR, 49, bb, 2, 110); S.n(DR, 49, 8, 2, 105)
    M = Mix(TOT); M.add(phone_filter(H.render()) * 1.5)
    M.add(ring(0.45, .45), 0.0); M.add(S.render()); M.add(bell(1568, 1.2, .35), R - .05); M.add(bell(2093, 1.0, .25), R + .1)
    M.add(bell(1760, 1.4, .3), S.t(bb)); return M

def western(R, TOT):
    """TRY ME: western standoff (original): lone whistle + twang -> whip + timpani -> gallop + mariachi trumpets."""
    bpm = 60 * 4 / R; bb = bb_for(R, TOT, 4, bpm, 1.2, 1); S = Song([(0, bpm)], limit=bb)
    S.prog(0, 78, 110, bend=2); S.prog(1, 25, 105); S.prog(2, 56, 115); S.prog(3, 47, 120); S.prog(4, 32, 110); S.prog(5, 56, 100); S.prog(6, 48, 80)
    S.seq(0, 0, [('A4', .5), ('D5', 1.5), ('C5', .5), ('A4', .5), ('G4', .5), ('A4', .5)], 105, .95)
    S.bend(0, .5, -4096); S.bend(0, .7, 0)
    for b in (0, 2): S.n(1, ['D3', 'A3', 'D4'], b, 1.8, 90)
    for k in range(16): S.cc(1, k / 4, 11, 127 if k % 2 == 0 else 70)
    for k in range(8): S.n(3, 'A1', 3 + k / 8, .1, 70 + k * 6)
    S.n(3, 'D2', 4, 1, 127); S.n(DR, 49, 4, 2, 115)
    for b in np.arange(4, bb, 1):  # gallop
        for off, w, v in ((0, 77, 100), (.33, 76, 75), (.66, 76, 85)): S.n(DR, w, b + off, .08, v)
        S.n(4, 'D2' if (b // 2) % 2 == 0 else 'A1', b, .4, 110); S.n(1, ['D3', 'A3'] if (b // 2) % 2 == 0 else ['C#3', 'A3'], b + .5, .2, 85)
    tr = [('D5', .33), ('F5', .33), ('A5', .34), ('G5', 1), ('F5', .5), ('E5', .5), ('D5', 1), ('C#5', .5), ('E5', .5), ('A4', 1), ('D5', .33), ('E5', .33), ('F5', .34), ('E5', 1)]
    S.seq(2, 4.5, tr, 110, .9); S.seq(5, 4.5, tr, 90, .9, -1)
    S.n(6, ['D3', 'A3', 'D4', 'F4'], 4, bb - 4, 70)
    for ch, p, v in ((2, 'D5', 120), (5, 'A4', 110), (6, ['D3', 'A3', 'D4', 'F4'], 110), (4, 'D2', 120), (3, 'D2', 127), (1, ['D3', 'A3', 'D4'], 110)):
        S.n(ch, p, bb, 1.5, v, True)
    S.n(DR, 57, bb, 2, 115, True)
    M = Mix(TOT); M.add(S.render()); M.add(whip(.6), 0.0); M.add(whip(.8), R - 0.1); M.add(whip(.7), S.t(bb) - 0.1)
    M.add(slide(1800, 900, .5, .2), S.t(bb) + .3); return M

def robot(R, TOT):
    """MUST BE AI: robotic chiptune crooner swing (original) with glitch stutters, tape-stop into a big-band hit."""
    bpm = 60 * 16 / R; bb = bb_for(R, TOT, 16, bpm); S = Song([(0, bpm)], limit=bb)
    S.prog(0, 80, 95); S.prog(1, 11, 90); S.prog(2, 32, 115); S.prog(3, 61, 120); S.prog(4, 56, 105); S.prog(5, 65, 100)
    sw = lambda b: b + (0.17 if abs(b % 1 - .5) < 1e-6 else 0)
    prog_ = [(['A3', 'D4', 'F4'], 'F2'), (['A3', 'C4', 'F#4'], 'D2'), (['Bb3', 'D4', 'F4'], 'G2'), (['Bb3', 'E4', 'G4'], 'C2')]
    walk = {'F2': ['F2', 'A2', 'C3', 'D3'], 'D2': ['D2', 'F#2', 'A2', 'C3'], 'G2': ['G2', 'Bb2', 'D3', 'F3'], 'C2': ['C2', 'E2', 'G2', 'Bb2']}
    for bar in range(0, int(bb // 4) + 1):
        chd, root = prog_[bar % 4]
        for k in range(4):
            b = bar * 4 + k; S.n(2, walk[root][k], b, .8, 100); S.n(DR, 51, b, .2, 70); S.n(DR, 51, sw(b + .5), .1, 55)
            if k % 2: S.n(DR, 44, b, .1, 70); S.n(DR, 38, b, .1, 45 if b < 16 else 80)
            if b >= 16: S.n(DR, 36, b, .15, 80)
        S.n(1, chd, bar * 4, .4, 80); S.n(1, chd, sw(bar * 4 + 1.5), .4, 70); S.n(1, chd, bar * 4 + 3, .4, 70)
        if bar * 4 >= 16:
            for off in (0, 1.5, 3): S.n(3, [P(x) + 12 for x in chd], sw(bar * 4 + off), .4, 115)
    mel = [('r', .5), ('A4', .5), ('C5', .5), ('D5', .5), ('F5', 2), ('E5', .5), ('D5', .5), ('C5', .5), ('A4', 1.5), ('Bb4', .5), ('D5', .5),
           ('F5', .5), ('E5', .5), ('D5', 1), ('C5', 1), ('A4', .5), ('G4', .5), ('A4', .5), ('C5', .5), ('F5', 2)]
    b = 0
    for p, d in mel:
        if p != 'r': S.n(0, p, sw(b), d * .9, 105)
        b += d
    shout = [('F5', .5), ('A5', .5), ('G5', .5), ('F5', .5), ('D5', 1), ('F5', .5), ('E5', 1.5), ('C5', .5), ('D5', .5), ('F5', .5), ('G5', .5)]
    b = 16.5
    for p, d in shout:
        S.n(4, p, sw(b), d * .85, 115); S.n(5, P(p) - 12, sw(b), d * .85, 95); S.n(0, p, sw(b), d * .85, 80); b += d
    S.n(DR, 49, 16, 2, 115, True)
    for ch, p, v in ((3, ['A4', 'C5', 'D5', 'F5'], 125), (4, 'F5', 120), (2, 'F2', 120), (0, 'F5', 100), (1, ['A3', 'D4', 'F4'], 100)):
        S.n(ch, p, bb, 1.3, v, True)
    S.n(DR, 49, bb, 2, 120, True); S.n(DR, 36, bb, .3, 120, True)
    M = Mix(TOT); M.add(modem(.35), 0.0); M.add(S.render(), 0.0)
    M.stutter(S.t(6), 60 / bpm / 4, 4); M.stutter(S.t(11.5), 60 / bpm / 8, 6)
    M.tapestop(S.t(15.25), R - 0.02); M.add(boom(.6, 50), R); M.add(bleep([880, 1320, 1760], .07, .3), R + .05)
    M.add(bleep([1320, 880], .1, .3), S.t(bb) + .5); return M

THEMES = dict(xmas=xmas, crime=crime, spooky=spooky, seduce=seduce, sitar=sitar, wedding=wedding, soap=soap, phone=phone, western=western, robot=robot)
if __name__ == '__main__':
    th, R, TOT, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
    THEMES[th](R, TOT).master(out); print('ok', th, out)
