#!/usr/bin/env python3
"""«Şəhid Əli — güləş» üçün sakit, düşündürücü fon musiqisi (sözsüz), numpy ilə sintez — lisenziya problemi yoxdur.
Yumşaq pad (D minor → B♭ → F → C), nadir piano-ya bənzər notlar; flashback hissəsində bir az daha işıqlı.
Nəticə: audio_src/music.wav (48 kHz, stereo)."""
import numpy as np, wave, os

SR = 48000
T = 94.0
os.makedirs('audio_src', exist_ok=True)
t = np.arange(int(T * SR)) / SR
rng = np.random.default_rng(11)


def hz(n):  # MIDI → Hz
    return 440.0 * 2 ** ((n - 69) / 12)


def env(n, a, r):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] *= np.linspace(1, 0, nr)
    return e


L = np.zeros_like(t)
R = np.zeros_like(t)

# Akkordlar (MIDI), hər biri 6 san: Dm, B♭, F, C, Gm, B♭, Dm, A(sus)
prog = [[50, 57, 62, 65], [46, 53, 62, 65], [41, 53, 60, 65], [48, 55, 60, 64],
        [43, 55, 58, 62], [46, 53, 58, 62], [50, 57, 62, 65], [45, 52, 57, 61]]
CH = 6.0
for k in range(int(T / CH) + 1):
    ch = prog[k % len(prog)]
    s = int(k * CH * SR)
    n = int((CH + 2.0) * SR)
    if s >= len(t):
        break
    n = min(n, len(t) - s)
    tt = np.arange(n) / SR
    e = env(n, 2.0, 2.5)
    for j, m in enumerate(ch):
        f = hz(m)
        det = 1 + 0.0025 * (j - 1.5)
        v = (np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * 2 * f * det * tt)
             + 0.12 * np.sin(2 * np.pi * 3 * f * tt)) * e
        trem = 1 + 0.08 * np.sin(2 * np.pi * 0.17 * tt + j)
        pan = 0.35 + 0.1 * j
        L[s:s + n] += v * trem * (1 - pan) * 0.05
        R[s:s + n] += v * trem * pan * 0.05

# Piano-ya bənzər notlar (sönən harmoniklər), sakit melodiya
mel = [74, 72, 69, 70, 69, 65, 67, 69, 74, 72, 70, 69, 65, 62, 64, 65,
       69, 67, 65, 64, 62, 65, 69, 74]
step = 2.0
for i in range(int(T / step) - 2):
    if i % 4 == 3:
        continue  # nəfəs yeri
    m = mel[i % len(mel)]
    s = int((1.0 + i * step + rng.uniform(-0.05, 0.05)) * SR)
    n = min(int(3.5 * SR), len(t) - s)
    if n <= 0:
        break
    tt = np.arange(n) / SR
    f = hz(m)
    v = sum(a * np.sin(2 * np.pi * f * h * tt) * np.exp(-tt * (1.2 + h * 0.9))
            for h, a in [(1, 1.0), (2, 0.4), (3, 0.18), (4, 0.08)])
    v *= np.minimum(1, tt / 0.006) * 0.09
    p = 0.5 + 0.25 * np.sin(i)
    L[s:s + n] += v * (1 - p)
    R[s:s + n] += v * p

# Sadə reverb (bir neçə gecikmə)
def verb(x):
    y = x.copy()
    for d, g in [(0.031, 0.35), (0.047, 0.3), (0.071, 0.25), (0.113, 0.2), (0.173, 0.15), (0.257, 0.1)]:
        k = int(d * SR)
        y[k:] += g * x[:-k]
    return y

L, R = verb(L), verb(R)
mix = np.stack([L, R], 1)
mix *= env(len(t), 3.0, 5.0)[:, None]
mix /= np.max(np.abs(mix)) / 0.7
with wave.open('audio_src/music.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('audio_src/music.wav')
