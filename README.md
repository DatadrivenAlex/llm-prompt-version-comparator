# Llm Prompt Version Comparator

Compare paired prompt-version outcomes with explicit missing items, direction and slice summaries.

## Run

Python 3.11+; no runtime dependencies.

```sh
python main.py example.json
python -m pip install pytest
python -m pytest -q
```

The example is synthetic and this is an AI-assisted demonstration, not a production service. Edit a copy of `example.json` to use your own input; output is JSON. Invalid inputs return exit code 2.

## Scope and limitations

Compares recorded numerical scores, not model outputs or statistical significance. Input scores must be comparable across both versions.

Tests cover normal cases, invalid input and boundaries. Source is intentionally compact for inspection and extension.

## Example input

```json
{
  "direction": "higher",
  "rows": [
    {
      "id": "q1",
      "slice": "finance",
      "baseline": 0.7,
      "candidate": 0.9
    },
    {
      "id": "q2",
      "slice": "finance",
      "baseline": 0.5,
      "candidate": 0.4
    },
    {
      "id": "q3",
      "slice": "other",
      "baseline": 0.5,
      "candidate": null
    }
  ]
}
```

## Example output

```json
{
  "paired_count": 2,
  "missing_ids": [
    "q3"
  ],
  "mean_improvement": 0.050000000000000044,
  "slices": {
    "finance": {
      "count": 2,
      "mean_improvement": 0.050000000000000044
    }
  },
  "pairs": [
    {
      "id": "q1",
      "slice": "finance",
      "improvement": 0.20000000000000007
    },
    {
      "id": "q2",
      "slice": "finance",
      "improvement": -0.09999999999999998
    }
  ]
}
```
