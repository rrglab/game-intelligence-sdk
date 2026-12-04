# Game Intelligence SDK — manifest contracts

Publisher-side structural validation of candidate AI agent manifests: game identity, version, policy, digest format and reproducible seed.

**Using an AI agent?** Start with [AGENTS.md](AGENTS.md) for the verification commands, source entry points and limits.

## Quick start

```sh
git clone https://github.com/rrglab/game-intelligence-sdk.git
cd game-intelligence-sdk
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e .
python -m unittest discover -s tests -v
python examples/demo.py
```

Python 3.11+. No runtime dependencies. Does not read, import or execute candidate code, verify digest contents, qualify agents for competition, or provide a sandbox. Publisher-side verification is required. The private companion engine and customer lab are not included.

MIT.
