# Sampler signal changes

```scrut {fail_fast: true}
$ source "${TESTDIR}/../fixtures/sampler-report.bash" \
>   && uv run --script "${TESTDIR}/../fixtures/make_sampler_cases.py" "${TMPDIR}"
```

## Mono gain shift

```scrut
$ sampler_report mono gain
integer delay    : +0 samples (+0.0000 ms)   [+ = bounce late]
mono
level (rms b/a)  : -6.0206 dB
best-fit gain    : -6.0206 dB
correlation      : +1.00000000
VERDICT: not transparent. Largest residual is -24.3 dBFS on mono, -6.0 dB relative to the source.
```

## Quarter-sample delay

```scrut
$ sampler_report fractional-source fractional-late 1
integer delay    : +0 samples (+0.0000 ms)   [+ = bounce late]
mono
fractional delay : +0.2500 samples (+5.21 us)
level \(rms b/a\)  : [+-]0\.0000 dB (regex)
best-fit gain    : -0.9137 dB
correlation      : +0.90015202
VERDICT: not transparent. Largest residual is -25.3 dBFS on mono, -7.0 dB relative to the source.
correlation is short of 1, so no single scalar gain explains the bounce. Read the |B/A| panel rather than the gain figures.
```

## Band-limited bounce

The filter removes energy and changes the shape of the signal, so the RMS
level and best-fit gain differ.

```scrut
$ sampler_report mono band-limited
integer delay    : +0 samples (+0.0000 ms)   [+ = bounce late]
mono
level (rms b/a)  : -1.7332 dB
best-fit gain    : -3.4664 dB
correlation      : +0.81910385
VERDICT: not transparent. Largest residual is -23.1 dBFS on mono, -4.8 dB relative to the source.
correlation is short of 1, so no single scalar gain explains the bounce. Read the |B/A| panel rather than the gain figures.
```

## Mono polarity inversion

```scrut
$ sampler_report mono inverted
integer delay    : +0 samples (+0.0000 ms)   [+ = bounce late]
mono
level (rms b/a)  : +0.0000 dB
best-fit gain    : +0.0000 dB  (polarity inverted)
correlation      : -1.00000000
VERDICT: not transparent. Largest residual is -12.3 dBFS on mono, +6.0 dB relative to the source.
polarity inverted on mono. The residual there is the sum of the two signals rather than their difference, so it reads about 6 dB high.
```

## Opposite half-decibel shifts in stereo

```scrut
$ sampler_report stereo stereo-gain
integer delay    : +0 samples (+0.0000 ms)   [+ = bounce late]
ch0
level (rms b/a)  : -0.5000 dB
best-fit gain    : -0.5000 dB
correlation      : +1.00000000
ch1
level (rms b/a)  : +0.5000 dB
best-fit gain    : +0.5000 dB
correlation      : +1.00000000
VERDICT: not transparent. Largest residual is -42.5 dBFS on ch1, -24.5 dB relative to the source.
```

## Polarity inversion on one side of a stereo bounce

```scrut
$ sampler_report stereo stereo-inverted
integer delay    : +0 samples (+0.0000 ms)   [+ = bounce late]
ch0
level (rms b/a)  : +0.0000 dB
best-fit gain    : +0.0000 dB
correlation      : +1.00000000
ch1
level (rms b/a)  : +0.0000 dB
best-fit gain    : +0.0000 dB  (polarity inverted)
correlation      : -1.00000000
VERDICT: not transparent. Largest residual is -11.9 dBFS on ch1, +6.0 dB relative to the source.
polarity inverted on ch1. The residual there is the sum of the two signals rather than their difference, so it reads about 6 dB high.
residual is exactly zero on ch0, so whatever happened did not happen there.
```
