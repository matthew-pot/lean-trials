# lean-trials

English | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [한국어](README.ko.md)

An agent skill that helps you know when to stop an experiment. You set a stopping rule before you start, get a clear continue-or-stop answer as results come in, and note what would make it worth trying again. It is made for people who build with AI (training runs, prompt and agent experiments), and also works for A/B tests and process changes.

## What it does

1. **Before:** fills in a short card: question, prediction, smallest gain that counts, budget, stop rule, final check.
2. **During:** gives each trial one verdict. A fault stops it at once. One flat round gets one more try. Two flat rounds in a row stop it.
3. **After:** writes a log entry, for failures too, with an observable event that would reopen the trial.

## Ask for it like this

- "Which of these training runs should I stop?"
- "Plan an experiment to improve this prompt."
- "Write the log entry for this A/B test."

## Install

In Claude Code:

```
/plugin marketplace add matthew-pot/lean-trials
/plugin install lean-trials@lean-trials
```

Or copy `plugin/skills/lean-trials` into `~/.claude/skills/`. The folder follows the [Agent Skills](https://agentskills.io) format; other tools that read it have not been tested.

## The script

Optional, and not part of the plugin: the skill applies the same rule by itself. Use the script when you want to check a verdict or call it from your own code. It needs Python 3 and nothing else, and it only reads its arguments and prints one line.

```bash
python3 tools/verdict.py --scores 0.60,0.65,0.65 --min-gain 0.01
# CONTINUE: flat for 1 of 2 rounds | best: round 1 (0.65)
```

## What testing showed

The same prompts were run with and without the skill, in an empty folder, on Claude Sonnet 5.6. The samples are small.

| Test | Without | With |
|---|---|---|
| Plan states a predicted result and a stop rule | 0 of 3 | 3 of 3 |
| A run that was flat once gets the same verdict every time | no (2 pause, 1 stop) | yes, 5 of 5 |
| New ideas wait until a slot is free on one GPU | 0 of 3 | 5 of 5 |
| Eight runs judged by the stated rule, all correct | 5 of 8 tries | 5 of 5 tries |
| Skill stays quiet on unrelated requests | - | 5 of 5 |

Without the skill, the model already kept a hold-out set, ignored sunk cost, warned about lucky winners, and advised against continuing a plainly flat series. The skill adds little there. The tests show that answers follow the method. They do not show that the method leads to better results in real projects.

## Limits

2 flat rounds, 2 open trials at once and 1 trial in 5 for learning are starting values, not proven optima. Change them on the card before a trial starts.

## Development

```bash
python3 tests/test_verdict.py        # unit tests
evals/run.sh skill L2 1              # one prompt with the skill (calls Claude, uses your quota)
evals/run.sh base L2 1               # the same prompt without it
```

## Related

[related-fields](https://github.com/matthew-pot/related-fields) finds ideas in other fields. Its "first small test" can become the starting card here.

Written from scratch. The idea of predicting before an experiment is also found in [autoresearch](https://github.com/Orchestra-Research/AI-Research-SKILLs) and [toyota-kata](https://github.com/vnovakovits/claude-skills).

## License

MIT
