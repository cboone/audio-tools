# Sampler unpaired bounce validation

The verdict checks unpaired bounce channels before alignment. A three-channel bounce with a single `+0.5` sample at frame 6020 now fails against a 6,000-frame stereo source. A silent extra channel still permits a pass. An unpaired source channel already prevented a pass, regardless of its samples, and the reversed fixture confirms that behavior.

## Local reviews

- Anti-pattern and cleanup, one Nit round. The anti-pattern pass and four cleanup aspects completed. The cleanup altitude aspect suggested indexing the sample relative to the source length. The literal frame and channel preserve the filed reproduction. The round ended clean at Nit.
- Focused Codex review, one Nit round. The tests aspect reported an Important coverage gap for content before the aligned start of a delayed bounce. The new cases exercise a 37-sample delay with content on the unpaired channel and with that channel silent. Both cases matched the existing fix. The review status is `ended: fixes changed no behavior`. Code and comments returned no findings. The change touches neither error handling nor types.
- Comment and prose trims, one pass each. The prose trim clarified the coverage instruction and the verdict description. Both rewrites of the delay-estimate explanation were declined because the change only reuses channel indices from that step.

## Checked defects

The named Scrut cases caught each defect in a private copy. The variants restore the old overlap-only check, reject a silent extra bounce tail, ignore an unpaired source channel, miss content in the lead-in, and reject a delayed bounce with a silent extra channel.

- `plant trim-before-checking-unpaired-bounce: named assertion reached; red exit 50; restored; green exit 0.`
- `plant reject-silent-tail: named assertion reached; red exit 50; restored; green exit 0.`
- `plant ignore-unpaired-source: named assertion reached; red exit 50; restored; green exit 0.`
- `plant trim-bounce-lead-before-checking: named assertion reached; red exit 50; restored; green exit 0.`
- `plant reject-delayed-silent-extra-channel: named assertion reached; red exit 50; restored; green exit 0.`
