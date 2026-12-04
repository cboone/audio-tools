# audio-tools

Command-line tools for audio engineers, musicians and audio software developers who measure digital audio signal paths.

## Getting started

Install [`uv`](https://docs.astral.sh/uv/). The scripts require Python 3.10 or later, which `uv` can install automatically. On first run, `uv` also installs each script's dependencies into its own environment.

Before testing a sampler, run the [bounce-chain control](./tools/sampler-nulltest/#step-0-prove-the-bounce-chain-before-measuring-the-sampler) to check whether bouncing itself changes the signal.

Run the examples from the repository root. Replace `source.wav` and `bounced.wav` with your source and bounce paths.

```bash
# Compare a bounce against the source that produced it.
uv run tools/sampler-nulltest/nulltest.py source.wav bounced.wav

# Render 18 test signals of roughly 7.7 MB each. Keep --outdir to put them
# outside the checkout. Without it, the script writes to the current directory.
uv run tools/test-signals/maketones.py --outdir ~/Music/tones
```

The `uv run --script` shebang lets you run the scripts directly.

```bash
./tools/sampler-nulltest/nulltest.py source.wav bounced.wav
```

## Tools

| Tool                                            | Question it answers                                                  |
| ----------------------------------------------- | -------------------------------------------------------------------- |
| [`sampler-nulltest`](./tools/sampler-nulltest/) | What changed between the source and the bounce?                      |
| [`test-signals`](./tools/test-signals/)         | Does a meter, scope or plugin display read a known signal correctly? |

## Development

```bash
make lint        # ruff check
make fmt         # ruff format --check
make text-lint   # markdownlint, Prettier and cspell
make test-scrut  # scrut CLI snapshot tests
make test-all    # all of the above
make help        # list all targets
```

See [CONTRIBUTING.md](./CONTRIBUTING.md) for the full development setup.

## License

[MIT License](./LICENSE). TL;DR: Do whatever you want with this software, just keep the copyright notice included. The authors aren't liable if something goes wrong.
