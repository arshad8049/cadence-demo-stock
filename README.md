# stock-py (Quarterback Cadence second-stack demo)

A tiny stock reorder calculator. Quantities are whole units; a partial unit always rounds up.

```
python3 -m pytest -q
```

Demo material for the Quarterback Cadence release test (KAN-131). Branches: `main` (baseline),
`add-safety-stock` (the change under review), `fix-rounding` (the fix, on top of `add-safety-stock`).
