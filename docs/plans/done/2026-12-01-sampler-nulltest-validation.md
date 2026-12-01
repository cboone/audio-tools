# Sampler null-test validation

The Scrut suite covers the 20 synthetic cases in [audio-tools issue 6](https://github.com/cboone/audio-tools/issues/6). The fixtures reuse the seeded noise probe and run through the sampler CLI. The tests check verdicts, reported measurements, and channel accounting.

## Existing verdict defect

A 6,000-frame stereo source and a 6,149-frame three-channel bounce match on the first two channels. The third bounce channel is zero through the overlap and contains a single sample of 0.5 at zero-based frame 6020. The CLI reports zero delay and a bit-identical verdict. It also calls the third channel silent, because it looks for unpaired channel content after trimming to the overlap.

The regression case for an extra channel carrying content places that content within the overlap. The tail-only result was reproduced separately and reported to PROJECTS for follow-up.

## Local reviews

- Anti-pattern and cleanup, one Nit round. The anti-pattern review found the old coverage note in the sampler's agent instructions. Editing those instructions falls outside the test-only scope. The efficiency review suggested generating only the fixtures each document uses. The shared setup stays simpler and generated all 24 files in 0.17 seconds in a local measurement.
- Focused Codex review, one Nit round. Code, error handling, tests, and comments returned no findings in the changed files. The change adds no types.
- Comment and prose trims, one round each. The comment trim proposed no edits. The prose trim proposed shortening the band-limited description, which Scrut uses as the case title in defect output. The title was retained to preserve the checked evidence.

## Checked defects

Each variant changed one decision or calculation in a private source copy. The verifier required the named Scrut assertion to report a mismatch after a successful CLI analysis.

| Planted defect                        | Scrut document                                                              | Observed mismatch                             | Test case                                                                     |
| ------------------------------------- | --------------------------------------------------------------------------- | --------------------------------------------- | ----------------------------------------------------------------------------- |
| Reject offset plus channel expansion  | [sampler-alignment.md](../../../tests/scrut/sampler-alignment.md)           | Reported `VERDICT: not transparent.`          | Combined start offset, trailing silence, channel expansion, and format change |
| Average channel delay references      | [sampler-alignment.md](../../../tests/scrut/sampler-alignment.md)           | Reported `integer delay    : +0 samples`      | Delayed anti-phase stereo                                                     |
| Invert exact match predicate          | [sampler-alignment.md](../../../tests/scrut/sampler-alignment.md)           | Reported `VERDICT: not transparent.`          | Identical samples                                                             |
| Trim late bounce at wrong end         | [sampler-alignment.md](../../../tests/scrut/sampler-alignment.md)           | Reported `VERDICT: not transparent.`          | Whole-sample delay with a late bounce                                         |
| Pad early bounce at wrong end         | [sampler-alignment.md](../../../tests/scrut/sampler-alignment.md)           | Reported `VERDICT: not transparent.`          | Whole-sample delay with an early bounce                                       |
| Require equal stored lengths          | [sampler-alignment.md](../../../tests/scrut/sampler-alignment.md)           | Reported `VERDICT: not transparent.`          | Trailing silence                                                              |
| Normalize PCM by positive maximum     | [sampler-alignment.md](../../../tests/scrut/sampler-alignment.md)           | Reported `VERDICT: not transparent.`          | Equivalent PCM and float samples                                              |
| Make level loss positive              | [sampler-signal-changes.md](../../../tests/scrut/sampler-signal-changes.md) | Reported `level (rms b/a)  : +6.0206 dB`      | Mono gain shift                                                               |
| Reverse fractional delay sign         | [sampler-signal-changes.md](../../../tests/scrut/sampler-signal-changes.md) | Reported `fractional delay : -0.2500 samples` | Quarter-sample delay                                                          |
| Report RMS ratio as best fit          | [sampler-signal-changes.md](../../../tests/scrut/sampler-signal-changes.md) | Reported `best-fit gain    : -1.7332 dB`      | Band-limited bounce                                                           |
| Ignore negative correlation peaks     | [sampler-signal-changes.md](../../../tests/scrut/sampler-signal-changes.md) | Lost `correlation      : -1.00000000`         | Mono polarity inversion                                                       |
| Average stereo before analysis        | [sampler-signal-changes.md](../../../tests/scrut/sampler-signal-changes.md) | Lost `level (rms b/a)  : -0.5000 dB`          | Opposite half-decibel shifts in stereo                                        |
| Lose per channel polarity sign        | [sampler-signal-changes.md](../../../tests/scrut/sampler-signal-changes.md) | Reported `polarity inverted on ch0.`          | Polarity inversion on one side of a stereo bounce                             |
| Reject exact mono expansion           | [sampler-channel-layout.md](../../../tests/scrut/sampler-channel-layout.md) | Reported `VERDICT: not transparent.`          | Mono duplicated exactly to stereo                                             |
| Compare only first bounce channel     | [sampler-channel-layout.md](../../../tests/scrut/sampler-channel-layout.md) | Reported `VERDICT: bit-identical.`            | Mono expanded with a change on the second channel                             |
| Discard unpaired bounce content       | [sampler-channel-layout.md](../../../tests/scrut/sampler-channel-layout.md) | Reported `VERDICT: bit-identical.`            | Stereo bounce with an extra channel carrying content                          |
| Reject unpaired digital silence       | [sampler-channel-layout.md](../../../tests/scrut/sampler-channel-layout.md) | Reported `VERDICT: not transparent.`          | Stereo bounce with an extra silent channel                                    |
| Pair fold down positionally           | [sampler-channel-layout.md](../../../tests/scrut/sampler-channel-layout.md) | Reported `VERDICT: not transparent.`          | Dual mono folded down to one channel                                          |
| Average true stereo before comparison | [sampler-channel-layout.md](../../../tests/scrut/sampler-channel-layout.md) | Reported `VERDICT: bit-identical.`            | True stereo folded down to one channel                                        |
| Discard unpaired source content       | [sampler-channel-layout.md](../../../tests/scrut/sampler-channel-layout.md) | Reported `VERDICT: bit-identical.`            | Stereo bounce missing the third source channel                                |

All 20 named Scrut checks rejected their variants with exit 50. The original and restored checks passed with exit 0, as did the 3 comment-only controls.
