#!/bin/bash
set -eu
# Public scoring fixture. This uses the published key, not a reasoning model.
cat > /app/answers.json <<'END_ANSWERS'
{"E1": "C", "E2": "A", "E3": "B", "E4": "B", "F1": "B", "F2": "C", "F3": "A", "F4": "A", "Q1": "B", "Q2": "C", "Q3": "C", "Q4": "A"}
END_ANSWERS
