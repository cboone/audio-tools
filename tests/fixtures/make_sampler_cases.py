#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""Write deterministic source and bounce WAVs for the sampler Scrut tests."""

import argparse
import runpy
from pathlib import Path

import numpy as np
from scipy.io import wavfile

SAMPLE_RATE = 48_000
OFFSET = 37


def write_fixtures(directory):
    probe = Path(__file__).resolve().parents[2] / "tools/sampler-nulltest/maketest.py"
    white_noise = runpy.run_path(str(probe))["white_noise"]
    mono = white_noise(SAMPLE_RATE, seconds=0.125, seed=1).astype(np.float32)
    right = white_noise(SAMPLE_RATE, seconds=0.125, seed=2).astype(np.float32)
    pcm = np.rint(mono * 32768).astype(np.int16)
    exact_float = pcm.astype(np.float32) / 32768
    dual_mono = np.column_stack((exact_float, exact_float))
    anti_phase = np.column_stack((mono, -mono))
    stereo = np.column_stack((mono, right))

    def write(name, samples):
        wavfile.write(directory / f"{name}.wav", SAMPLE_RATE, samples)

    write("pcm", pcm)
    write("combined", np.pad(dual_mono, ((OFFSET, 149), (0, 0))))
    write("anti-phase", anti_phase)
    write("anti-phase-late", np.pad(anti_phase, ((OFFSET, 0), (0, 0))))

    # Leave silent margins so a same-length integer shift loses no signal.
    padded = np.pad(mono, 64)
    write("padded", padded)
    write("late", np.roll(padded, OFFSET))
    write("early", np.roll(padded, -OFFSET))
    write("extended", np.pad(mono, (0, 149)))
    write("exact-float", exact_float)

    write("mono", mono)
    write("mono-copy", mono)
    write("gain", mono * 0.5)
    write("inverted", -mono)
    spectrum = np.fft.rfft(mono)
    frequency = np.fft.rfftfreq(len(mono), d=1 / SAMPLE_RATE)
    band_limited = np.fft.irfft(spectrum * (frequency <= 16_000))
    write("band-limited", band_limited.astype(np.float32))

    # The Nyquist bin cannot carry an arbitrary phase in a real-valued signal.
    spectrum[-1] = 0
    phase = np.exp(-2j * np.pi * frequency * 0.25 / SAMPLE_RATE)
    write("fractional-source", np.fft.irfft(spectrum).astype(np.float32))
    write("fractional-late", np.fft.irfft(spectrum * phase).astype(np.float32))

    write("stereo", stereo)
    gain = 10 ** (np.array([-0.5, 0.5]) / 20)
    write("stereo-gain", (stereo * gain).astype(np.float32))
    write("stereo-inverted", np.column_stack((mono, -right)))
    write("dual-mono", dual_mono)
    write("expanded", np.column_stack((exact_float, exact_float * 0.5)))
    write("folded", stereo.mean(axis=1))
    write("extra-content", np.column_stack((stereo, -mono)))
    write("extra-silent", np.column_stack((stereo, np.zeros_like(mono))))
    extra_tail = np.pad(stereo, ((0, 149), (0, 1)))
    write("extra-silent-tail", extra_tail)
    extra_tail[6020, 2] = 0.5
    write("extra-content-tail", extra_tail)
    extra_lead = np.pad(stereo, ((OFFSET, 0), (0, 1)))
    write("extra-silent-lead", extra_lead)
    extra_lead[20, 2] = 0.5
    write("extra-content-lead", extra_lead)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    write_fixtures(parser.parse_args().directory)


if __name__ == "__main__":
    main()
