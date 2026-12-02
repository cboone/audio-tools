# Sampler channel layout

```scrut {fail_fast: true}
$ source "${TESTDIR}/../fixtures/sampler-report.bash" \
>   && uv run --script "${TESTDIR}/../fixtures/make_sampler_cases.py" "${TMPDIR}"
```

## Mono duplicated exactly to stereo

```scrut
$ sampler_report exact-float dual-mono
integer delay    : +0 samples (+0.0000 ms)   [+ = bounce late]
VERDICT: bit-identical. The signal path is transparent.
Every sample that lines up matches. What differs is a 1-to-2 channel expansion, every bounce channel matching the source exactly.
```

## Mono expanded with a change on the second channel

```scrut
$ sampler_report exact-float expanded
integer delay    : +0 samples (+0.0000 ms)   [+ = bounce late]
ch0
level (rms b/a)  : +0.0000 dB
best-fit gain    : +0.0000 dB
correlation      : +1.00000000
ch1
level (rms b/a)  : -6.0206 dB
best-fit gain    : -6.0206 dB
correlation      : +1.00000000
VERDICT: not transparent. Largest residual is -24.3 dBFS on ch1, -6.0 dB relative to the source.
residual is exactly zero on ch0, so whatever happened did not happen there.
channel counts differ (1 source, 2 bounce), so the single channel was compared against every channel on the other side in turn.
```

## Stereo bounce with an extra channel carrying content

```scrut
$ sampler_report stereo extra-content
integer delay    : +0 samples (+0.0000 ms)   [+ = bounce late]
VERDICT: not transparent. Every channel that could be paired matches the source exactly, but the channel layout leaves something unaccounted for.
bounce channels ch2 have no source counterpart and carry content, so they were compared against nothing and cannot count toward a pass.
```

## Stereo bounce with an extra silent channel

```scrut
$ sampler_report stereo extra-silent
integer delay    : +0 samples (+0.0000 ms)   [+ = bounce late]
VERDICT: bit-identical. The signal path is transparent.
Every sample that lines up matches. What differs is a channel count of 2 against 3, where the bounce channels with no source counterpart (ch2) carry digital silence.
```

## Extra bounce channel with content after the overlap

```scrut
$ sampler_report stereo extra-content-tail
integer delay    : +0 samples (+0.0000 ms)   [+ = bounce late]
VERDICT: not transparent. Every channel that could be paired matches the source exactly, but the channel layout leaves something unaccounted for.
bounce channels ch2 have no source counterpart and carry content, so they were compared against nothing and cannot count toward a pass.
```

## Extra bounce channel silent through the tail

```scrut
$ sampler_report stereo extra-silent-tail
integer delay    : +0 samples (+0.0000 ms)   [+ = bounce late]
VERDICT: bit-identical. The signal path is transparent.
Every sample that lines up matches. What differs is a length difference, the bounce region running past the end of the sample; a channel count of 2 against 3, where the bounce channels with no source counterpart (ch2) carry digital silence.
```

## Extra bounce channel with content before the aligned start

```scrut
$ sampler_report stereo extra-content-lead
integer delay    : +37 samples (+0.7708 ms)   [+ = bounce late]
VERDICT: not transparent. Every channel that could be paired matches the source exactly, but the channel layout leaves something unaccounted for.
bounce channels ch2 have no source counterpart and carry content, so they were compared against nothing and cannot count toward a pass.
```

## Extra bounce channel silent through the lead-in

```scrut
$ sampler_report stereo extra-silent-lead
integer delay    : +37 samples (+0.7708 ms)   [+ = bounce late]
VERDICT: bit-identical. The signal path is transparent.
Every sample that lines up matches. What differs is a +37-sample start offset, which is playback start position or plugin delay compensation; a length difference, the bounce region running past the end of the sample; a channel count of 2 against 3, where the bounce channels with no source counterpart (ch2) carry digital silence.
```

## Dual mono folded down to one channel

```scrut
$ sampler_report dual-mono exact-float
integer delay    : +0 samples (+0.0000 ms)   [+ = bounce late]
VERDICT: bit-identical. The signal path is transparent.
Every sample that lines up matches. What differs is a 2-to-1 channel fold-down, every source channel matching the bounce exactly.
```

## True stereo folded down to one channel

```scrut
$ sampler_report stereo folded
integer delay    : +0 samples (+0.0000 ms)   [+ = bounce late]
ch0
level (rms b/a)  : -2.8690 dB
best-fit gain    : -6.0768 dB
correlation      : +0.69121374
ch1
level (rms b/a)  : -3.1993 dB
best-fit gain    : -6.0726 dB
correlation      : +0.71834772
VERDICT: not transparent. Largest residual is -21.1 dBFS on ch0, -2.8 dB relative to the source.
correlation is short of 1, so no single scalar gain explains the bounce. Read the |B/A| panel rather than the gain figures.
channel counts differ (2 source, 1 bounce), so the single channel was compared against every channel on the other side in turn.
```

## Stereo bounce missing the third source channel

```scrut
$ sampler_report extra-content stereo
integer delay    : +0 samples (+0.0000 ms)   [+ = bounce late]
VERDICT: not transparent. Every channel that could be paired matches the source exactly, but the channel layout leaves something unaccounted for.
the bounce has no counterpart for source channels ch2, so that audio was dropped rather than passed through.
```

## Extra source channel with content after the overlap

```scrut
$ sampler_report extra-content-tail stereo
integer delay    : +0 samples (+0.0000 ms)   [+ = bounce late]
VERDICT: not transparent. Every channel that could be paired matches the source exactly, but the channel layout leaves something unaccounted for.
the bounce has no counterpart for source channels ch2, so that audio was dropped rather than passed through.
```
