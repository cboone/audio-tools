# Sampler alignment

```scrut {fail_fast: true}
$ source "${TESTDIR}/../fixtures/sampler-report.bash" \
>   && uv run --script "${TESTDIR}/../fixtures/make_sampler_cases.py" "${TMPDIR}"
```

## Combined start offset, trailing silence, channel expansion, and format change

```scrut
$ sampler_report pcm combined
integer delay    : +37 samples (+0.7708 ms)   [+ = bounce late]
VERDICT: bit-identical. The signal path is transparent.
Every sample that lines up matches. What differs is a +37-sample start offset, which is playback start position or plugin delay compensation; a length difference, the bounce region running past the end of the sample; a 1-to-2 channel expansion, every bounce channel matching the source exactly; a change of sample format from PCM_16 to FLOAT.
```

## Delayed anti-phase stereo

Both channels cancel in the mean. Finding the 37-sample delay requires a
channel pair that carries signal.

```scrut
$ sampler_report anti-phase anti-phase-late
integer delay    : +37 samples (+0.7708 ms)   [+ = bounce late]
VERDICT: bit-identical. The signal path is transparent.
Every sample that lines up matches. What differs is a +37-sample start offset, which is playback start position or plugin delay compensation; a length difference, the bounce region running past the end of the sample.
```

## Identical samples

```scrut
$ sampler_report mono mono-copy
integer delay    : +0 samples (+0.0000 ms)   [+ = bounce late]
VERDICT: bit-identical. The signal path is transparent.
```

## Whole-sample delay with a late bounce

```scrut
$ sampler_report padded late
integer delay    : +37 samples (+0.7708 ms)   [+ = bounce late]
VERDICT: bit-identical. The signal path is transparent.
Every sample that lines up matches. What differs is a +37-sample start offset, which is playback start position or plugin delay compensation.
```

## Whole-sample delay with an early bounce

```scrut
$ sampler_report padded early
integer delay    : -37 samples (-0.7708 ms)   [+ = bounce late]
VERDICT: bit-identical. The signal path is transparent.
Every sample that lines up matches. What differs is a -37-sample start offset, which is playback start position or plugin delay compensation.
```

## Trailing silence

```scrut
$ sampler_report mono extended
integer delay    : +0 samples (+0.0000 ms)   [+ = bounce late]
VERDICT: bit-identical. The signal path is transparent.
Every sample that lines up matches. What differs is a length difference, the bounce region running past the end of the sample.
```

## Equivalent PCM and float samples

```scrut
$ sampler_report pcm exact-float
integer delay    : +0 samples (+0.0000 ms)   [+ = bounce late]
VERDICT: bit-identical. The signal path is transparent.
Every sample that lines up matches. What differs is a change of sample format from PCM_16 to FLOAT.
```
