# Agent entry point — game-intelligence-sdk

`game_intelligence_sdk/` validates submitted manifest structure; use `examples/demo.py` for a sample publisher-side input. Read [README.md](README.md) for project scope.

## Verify locally

Use Python 3.11+ from a clean checkout. Run only the fixture commands below; report the exact revision, results and any skips.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e .
python -m unittest discover -s tests -v
python examples/demo.py
```

## Boundaries

Schema validation is not verification of candidate bytes, permission to compete, or proof of safety. Do not import or execute candidate code to validate a manifest.
