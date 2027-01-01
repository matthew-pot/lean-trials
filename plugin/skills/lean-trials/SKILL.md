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

The first score is the starting point. In the answer, number rounds the way the user does, and give the score with the number. If the user calls the first score round 1, or says that the fourth entry is round 4, then the first score is round 1 for every trial in that list. If they give no numbers, call the starting point round 0.

For a series of four or more scores, or for several trials, do not judge by eye. Walk through each series one round at a time and note the best round and the flat count after each one. The last line gives the verdict. Example, with a smallest gain of 0.02 and higher is better:

| Round | Score | Gain over best | Best round | Flat count |
|---|---|---|---|---|
| 0 | 0.50 | - | 0 | 0 |
| 1 | 0.56 | +0.06, counts | 1 | 0 |
| 2 | 0.57 | +0.01, flat | 1 | 1 |
| 3 | 0.59 | +0.03, counts | 3 | 0 |
| 4 | 0.60 | +0.01, flat | 3 | 1 |

Verdict: continue for one more round, keep round 3. Do this working for yourself; show only the verdicts unless the user asks for it.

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
