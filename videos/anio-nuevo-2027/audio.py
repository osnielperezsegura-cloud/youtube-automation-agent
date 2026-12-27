"""Banda sonora original sintetizada (20 s): python audio.py salida.wav"""
import sys
import wave

import numpy as np

SR, DUR = 48000, 20.0
N = int(SR * DUR)
rng = np.random.default_rng(2027)
mix = np.zeros((N, 2))


def add(sig, start, gain=1.0, pan=0.0):
    i = int(start * SR)
    if i >= N:
        return
    sig = sig[:N - i] * gain
    mix[i:i + len(sig), 0] += sig * np.sqrt((1 - pan) / 2)
    mix[i:i + len(sig), 1] += sig * np.sqrt((1 + pan) / 2)


def t_(d):
    return np.arange(int(d * SR)) / SR


def band(d, lo, hi):
    x = rng.standard_normal(int(d * SR))
    f = np.fft.rfft(x)
    fr = np.fft.rfftfreq(len(x), 1 / SR)
    f *= 1 / (1 + (lo / np.maximum(fr, 1)) ** 4) / (1 + (fr / hi) ** 4)
    y = np.fft.irfft(f, len(x))
    return y / (np.abs(y).max() + 1e-9)


def env(x, a=.01, r=.2):
    t = np.arange(len(x)) / SR
    return x * np.minimum(1, t / a) * np.minimum(1, (len(x) / SR - t) / r)


def tone(freq, d, harm=(1, .4, .2, .1), det=.003):
    t = t_(d)
    y = sum(a * (np.sin(2 * np.pi * freq * (k + 1) * t) + np.sin(2 * np.pi * freq * (k + 1) * (1 + det) * t + k))
            for k, a in enumerate(harm))
    return y / (2 * sum(harm))


def boom(f=48, d=1.6):
    t = t_(d)
    body = np.sin(2 * np.pi * (f * t + f * .8 * (1 - np.exp(-t * 9)) / 9)) * np.exp(-t * 3)
    return body + band(d, 30, 400) * np.exp(-t * 6) * .6


def hoof(hard=True):
    t = t_(.16)
    return (np.sin(2 * np.pi * (95 if hard else 70) * t) * np.exp(-t * 40)
            + band(.16, 300 if hard else 150, 2600 if hard else 900) * np.exp(-t * 55) * .7)


# viento en todo el video
w = band(DUR, 120, 900) * (.6 + .4 * np.sin(2 * np.pi * .17 * t_(DUR)))
add(env(w, 1.5, 1.5), 0, .09)
# parte oscura: acorde grave en re menor
for f, g in ((36.71, .5), (73.42, .4), (110.0, .22), (174.61, .12)):
    add(env(tone(f, 12.6), 1.2, 1.0), 0, g * .55)
# truenos (coinciden con los rayos)
for frame in (30, 188, 262, 330):
    d = 2.2
    add(env(band(d, 35, 700) * np.exp(-t_(d) * 1.8), .01, .3), (frame - 1) / 30, .5, rng.uniform(-.5, .5))
# derrumbe del 2026
add(boom(42, 2.2), 3.6, .9)
add(env(band(2.4, 60, 1500) * np.exp(-t_(2.4) * 1.2), .02, .4), 3.6, .5)
for _ in range(34):
    add(boom(rng.uniform(70, 140), .4), 3.6 + rng.uniform(0, 1.8), .16, rng.uniform(-.8, .8))
# galope: cuatro golpes por zancada (14 fotogramas)
cycle = 14 / 30
for a, b, hard, g in ((1.2, 3.0, True, .12), (3.0, 12.45, True, .42), (15.5, 17.0, False, .45)):
    c = np.ceil(a / cycle) * cycle
    while c < b:
        for off, v in ((0.0, .8), (.12, .9), (.45, 1.0), (.57, .85)):
            add(hoof(hard), c + off * cycle, g * v, rng.uniform(-.25, .25))
        c += cycle
# tambores que crecen
beat = 60 / 128
k, c = 0, 3.0
while c < 12.2:
    add(boom(55, .6), c, .22 + .3 * (c - 3) / 9)
    if c > 8 and k % 2:
        add(boom(62, .4), c + beat / 2, .25)
    c += beat
    k += 1
# subida hacia el salto y silencio en el aire
r = band(2.4, 400, 7000) * np.linspace(0, 1, int(2.4 * SR)) ** 3
add(env(r, .05, .05), 10.1, .35)
add(boom(50, 1.4), 12.5, .8)
for f in (146.83, 220.0, 293.66, 369.99):                    # suspension en re mayor
    add(env(tone(f, 3.2, (1, .3, .12)), 1.6, .4), 12.5, .14)
# aterrizaje y celebracion
add(boom(45, 2.0), 15.45, 1.0)
chords = [(15.5, (73.42, 146.83, 220, 293.66, 369.99, 440)), (17.0, (98.0, 196, 246.94, 293.66, 392, 493.88)),
          (18.5, (73.42, 220, 293.66, 369.99, 440, 587.33))]
for start, notes in chords:
    d = 1.75 if start < 18 else 1.5
    for f in notes:
        add(env(tone(f, d, (1, .55, .35, .2, .1)), .08, .25 if start < 18 else 1.0), start, .12)
for i, f in enumerate((587.33, 739.99, 880, 1174.66, 880, 987.77, 1174.66, 1479.98)):
    t = t_(1.2)
    bell = (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * f * 2.76 * t)) * np.exp(-t * 3.5)
    add(bell, 16.0 + i * .42, .13, (-1) ** i * .4)
for c in np.arange(15.5, 19.6, beat):
    add(boom(58, .5), c, .4)
    add(env(band(.12, 3000, 9000), .002, .1), c + beat / 2, .12)
# fuegos artificiales
for i in range(20):
    start = (494 + i * 5 if i < 8 else rng.integers(528, 588)) / 30
    pan = rng.uniform(-.8, .8)
    add(env(band(.5, 1500, 5000), .1, .2), start - .45, .05, pan)
    add(boom(rng.uniform(60, 110), .9), start, .24, pan)
    crack = band(1.1, 2000, 11000) * (rng.random(int(1.1 * SR)) > .995) * 1.0
    add(np.convolve(crack, np.exp(-np.arange(200) / 30), 'same') * np.exp(-t_(1.1) * 2.5), start + .08, .22, pan)

# reverberacion sencilla
ir_t = t_(1.3)
for ch in range(2):
    ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 4.5)
    ir /= np.sqrt((ir ** 2).sum())
    size = N + len(ir)
    wet = np.fft.irfft(np.fft.rfft(mix[:, ch], size) * np.fft.rfft(ir, size), size)[:N]
    mix[:, ch] += wet * .16
mix *= np.minimum(1, (DUR - np.arange(N) / SR) / .5)[:, None]
mix = np.tanh(mix / np.percentile(np.abs(mix), 99.5) * 1.1) * .89
with wave.open(sys.argv[1], 'wb') as f:
    f.setnchannels(2)
    f.setsampwidth(2)
    f.setframerate(SR)
    f.writeframes((mix * 32767).astype('<i2').tobytes())
