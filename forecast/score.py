"""Forecast error on a small, retrospective public exercise."""
import json
from pathlib import Path
import sys

# Values quoted to three decimals, consistently with the input.
OBSERVED = dict(S8=25.292, L5=17.833, W5=2.917, A5=10.083)
PERSISTENCE = dict(S8=24.875, L5=13.083, W5=2.333, A5=10.167)
TRANSFER = dict(S8=24.875, L5=16.542, W5=2.333, A5=10.167)

def evaluate(obj):
    if type(obj) != dict or obj.keys() != OBSERVED.keys():
        raise ValueError("Return exactly S8, L5, W5, A5")
    if any(type(v) not in (int, float) or not 0 <= v <= 1e9 for v in obj.values()):
        raise ValueError("Expected finite nonnegative values no greater than 1e9")
    losses = {k: abs(obj[k] - v) / v for k, v in OBSERVED.items()}
    return dict(reward=sum(max(0.,1.-v) for v in losses.values()) / len(losses),
                mean_absolute_percentage_error=100 * sum(losses.values()) / len(losses),
                absolute_relative_errors=losses)

def checked(pairs):
    if len(pairs) != len(dict(pairs)):
        raise ValueError("Duplicate key")
    return dict(pairs)

if __name__ == "__main__":
    answer = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"),object_pairs_hook=checked)
    print(json.dumps({k:evaluate(v) for k,v in (("model", answer), ("persistence", PERSISTENCE), ("transfer", TRANSFER))}, indent=2))
