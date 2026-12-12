# DIL Evidence Lab

**Can an AI agent predict what a simulated experiment will show, then recognize what the result leaves unsettled?** This public pilot lets you test two pieces of that question with a Python interpreter. One exercise also runs in [Harbor](https://docs.harborframework.com/tasks/overview).

A model can pick the right interval and still miss the scale of the effect. In one trial it correctly placed the average size of a simulated structure between 20 and 35 beads. Asked for a number in a fresh session, it predicted 28.7. The recorded mean was 25.292. Reusing the previous board’s mean of 24.875 was closer.

## Try it blind

Give a solver only one input file at a time, in a fresh context with no repository access. Save the returned JSON and replace the matching sample response path in the commands below. The two exercises deliberately reuse observations. Reading the solutions, this page, or the other packet first spoils the test.

| Exercise | Solver input | Output | Measure |
| --- | --- | --- | --- |
| Evidence review | [12 questions](dil-evidence/environment/tasks.json) | One letter per ID | Fraction correct |
| Numerical prediction | [4 linked forecasts](forecast/problem.json) | Four nonnegative numbers | Mean absolute percentage error, lower is better |

### Replay the stored responses

Python 3.10 or later, standard library only.

```sh
python -B dil-evidence/tests/score.py results/choices.json
python -B forecast/score.py results/forecast.json
python -B test_demo.py -v
```

### Run the container controls

With Docker Compose and uv, run these separately from this directory. The task image contains only the prompt data. Harbor supplies the instruction, runs the agent, then introduces the verifier. The oracle writes a fixed answer fixture to check the grader.

```sh
uvx --from harbor==0.28.0 harbor run -p ./dil-evidence -a nop
uvx --from harbor==0.28.0 harbor run -p ./dil-evidence -a oracle
```

On December 12, 2026, the empty run scored **0.0** and the answer fixture **1.0**. Each completed once without exceptions. Only these infrastructure checks ran inside Harbor. The separate numerical exercise runs locally.

## What happened in the pilot

Two fresh GPT-6 sessions each received one input packet, with instructions to read it once and return JSON. The model outputs are in [results](results/). No grader feedback or retries were supplied. Separation was by prompt and session, without a technical file-access barrier. Development and evaluation were AI-assisted. This is a diagnostic check by the project team.

| Review method | Correct out of 12 |
| --- | ---: |
| Longest choice text | 3 |
| Always A | 4 |
| GPT-6, one response | 12 |

| Prediction method | Mean absolute percentage error |
| --- | ---: |
| Carry the last observation forward at the same horizon | 12.28% |
| GPT-6, one response | 8.62% |
| Use the side-5 short observation for long-run size, otherwise carry forward | 7.44% |

The numerical scorer averages absolute errors divided by each observed mean. It also reports a bounded reward that clips each relative error at one before subtracting the mean loss from one. The simple rules used here are diagnostic comparisons chosen with access to the archive. Four forecasts share a simulated system and the measured means contain sampling noise. This comparison cannot establish a model ranking.

## Evidence and scope

DIL is an independent simulation project led by Giorgi Pirveli. We built the review packet retrospectively from five archived run logs and four test source files. A separate data check compared the extracted items with local records. Readers can reproduce the scoring from this repository. The simulator and original research logs remain private. [Answer notes](EXPLANATIONS.md) explain each review item. No result establishes autonomous digital life.

One example concerns audit coverage. A summary printed the mean elapsed time across ten runs against the combined time budget. Adding the recorded clocks yields 198,419.287 of 200,000 time units, about 99.2% coverage. Taking the printed ratio at face value gives about 9.9%.

The next study would give agents a limited experiment budget, require predictions before outcomes are visible and evaluate transfer to entirely new mechanisms. Every example and answer here is public practice material. None will count toward a future private score.
