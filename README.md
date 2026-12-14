# EMOS — deterministic enterprise scenario generator

Seeded enterprise events, reproducible action streams, simulation clocks, ledgers and replay digests. Generate identical synthetic worlds for controlled experiments with alternative policies.

**Using an AI agent?** Start with [AGENTS.md](AGENTS.md) for the verification commands, source entry points and limits.

## Quick start

```sh
git clone https://github.com/rrglab/emos-game.git
cd emos-game
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[test]'
python -m pytest -q
python examples/demo.py
```

Python 3.11+. No runtime dependencies. The 25 scenarios are illustrative assumptions, not measured market frequencies. The public extract does not include the proprietary decision engine, policy comparisons or research results. Simulation outcomes are conditional on the assumptions and do not prove real-world economic benefits.

 [RSAL 1.0](LICENSE), source-available.

## Licensing (prospective)
[RSAL 1.0](LICENSE): up to two commercial human users free; from the third a commercial license is required. AI agents do not count. Prior MIT grants remain valid. [Paid subscriptions](https://github.com/rrglab/rrglab/blob/main/COMMERCIAL-SUBSCRIPTION-POLICY.txt).
