# Agent entry point — emos-game

`src/` contains the seeded event and replay contracts. `examples/demo.py` exercises a synthetic scenario. Read [README.md](README.md) for project scope.

## Verify locally

Use Python 3.11+ from a clean checkout. Run only the fixture commands below; report the exact revision, results and any skips.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[test]'
python -m pytest -q
python examples/demo.py
```

## Boundaries

Compare policies with matched seeds and record the replay digest. The scenarios are illustrative assumptions, not measured market frequencies or evidence of real-world impact.
