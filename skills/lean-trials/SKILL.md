---
name: lean-trials
description: Use when planning, running or closing trials whose outcome is uncertain, such as model training, prompt or agent experiments, A/B tests, or process changes. Use when deciding whether to continue, stop, pause or restart a run, when progress has gone flat, when several ideas compete for the same GPU, budget or time, or when writing an experiment log entry. Not for debugging a known defect or general project planning.
---

# Lean Trials

Decide when to stop before you start, and record when to reopen.

**Core principle:** the waste in a trial is not failure. It is running past the point where the answer is known, and losing the answer afterwards.

## Before starting: fill in the card

Every trial gets a card before its first run. Show the whole card, in this form, in your answer, even when the user asks for a short plan: shorten the text around it instead. If the user has not given a value, propose one and mark it "proposed".

```
Trial:        name
Question:     what this will tell us
Prediction:   expected result as a number or range, and why
Measure:      metric, and the smallest gain that counts (above noise)
Round:        what one round is, and what it costs
Budget:       most rounds or cost to spend
Stop rule:    fault: at once / flat: 2 rounds in a row / warm-up: N rounds not counted
Final check:  data, people or cases kept out of every choice until the end
```

To find the noise, run the unchanged version twice. Set the smallest gain above that difference.

## While running: one verdict per trial

Take the first line that matches:

| Situation | Verdict |
|---|---|
| Fault: crash, NaN, broken measurement, broken rule | **Stop now.** Keep the best earlier round. A restart with a fix is a new trial with its own card |
| Budget used up | **Stop** |
| Still inside the declared warm-up | **Continue** |
| Flat for 2 rounds in a row | **Stop.** Keep the best round |
| Flat for 1 round | **Continue** for one more round. One flat round is not evidence |
| Improved | **Continue** |

"Flat" means not better than the **best round so far** by at least the smallest gain. Do not compare with the round just before: small gains add up, so with a smallest gain of 0.02, the series 0.50, 0.515, 0.53 is flat once and then improved. Count only the flat rounds at the end of the series. Keep the last round that counted as improved, not a later one that is better only by noise. Time already spent and who believes in the idea are not inputs.

For long series or many trials, use the script, so that the same numbers always get the same verdict. For a few short series, the table is enough.

```bash
python3 /full/path/to/this/skill/scripts/verdict.py --scores 0.60,0.65,0.65 --min-gain 0.01
# CONTINUE: flat for 1 of 2 rounds | best: round 1 (0.65)
```

Write one plain command per trial, with the full path and no `cd`, loop or variable: permission checks often block those. The first score is the starting point. Options: `--patience 2`, `--warmup 3`, `--max-rounds 8`, `--lower-is-better`. Write a failed round as `nan`. Without Python, apply the table by hand.

**How many at once:** at most 2 open trials on a shared resource. A trial that gets "continue" is open, even while it waits. New ideas go in a queue, in order, each with a card. About 1 trial in 5 should be chosen for what it can teach, not for its chance of winning.

## When closing: write the log entry

A trial is closed only when its entry is written. Failed trials get the same entry. All fields are required.

```
## name (date) - confirmed / not confirmed / stopped
Question / Prediction:  copied from the card; if none was written beforehand, say so
Result:                 numbers, rounds used, cost
Why stopped:            which line of the table or card
Learned:                what this rules out, and what it does not
Final check:            result on the kept-out data, or "not done"
Reopen when:            an observable event, such as "the new data set arrives" or "traffic passes 2,000 a week"
```

The winner of many tries is partly lucky. Until the final check is done, the status is "not confirmed".

"Reopen when" names something that can be noticed. "If we have time" cannot. If nothing could change the answer, write "never" and the reason.

## Defaults

2 flat rounds, 2 open trials and 1 in 5 for learning are starting values, not proven optima. Change them on the card, before the trial starts. Use more patience when rounds are cheap or noisy.
