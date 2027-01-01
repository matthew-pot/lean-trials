#!/usr/bin/env python3
"""Decide whether a trial should continue, from its scores so far. Standard library only."""
import argparse
import math
import sys


def verdict(scores, min_gain, patience=2, warmup=0, max_rounds=None, lower_is_better=False):
    """scores[0] is the starting point; scores[k] is the result of round k. Returns (decision, reason, best_round)."""
    if not scores or not math.isfinite(scores[0]):
        raise ValueError("the starting score must be a finite number")
    if not 0 < min_gain < math.inf or patience < 1 or warmup < 0 or (max_rounds is not None and max_rounds < 1):
        raise ValueError("min-gain must be a number above 0, patience and max-rounds at least 1, warmup at least 0")
    sign = -1 if lower_is_better else 1
    best, flat = 0, 0
    for k, score in enumerate(scores[1:], 1):
        if not math.isfinite(score):
            return "STOP", f"fault in round {k}", best
        # Rounding can make 0.61 - 0.60 fall just short of 0.01. The allowance follows the size of the scores.
        gain = sign * (score - scores[best])
        slack = 4 * sys.float_info.epsilon * max(abs(score), abs(scores[best]))
        if gain > 0 and gain >= min_gain - slack:
            best, flat = k, 0
        elif k > warmup:
            flat += 1
    done = len(scores) - 1
    # Same order as the table in SKILL.md.
    if max_rounds is not None and done >= max_rounds:
        return "STOP", f"budget of {max_rounds} rounds used", best
    # Judge the state now: a flat stretch that a later round has already broken does not count.
    if flat >= patience:
        return "STOP", f"flat for {flat} rounds in a row", best
    if 0 < done <= warmup:
        return "CONTINUE", f"warm-up, round {done} of {warmup}", best
    if flat:
        return "CONTINUE", f"flat for {flat} of {patience} rounds", best
    return "CONTINUE", "improving" if done else "no rounds yet", best


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--scores", required=True, help="comma-separated, starting point first; write a failed round as nan")
    p.add_argument("--min-gain", type=float, required=True, help="smallest gain that counts, above noise")
    p.add_argument("--patience", type=int, default=2, help="flat rounds in a row before stopping (default 2)")
    p.add_argument("--warmup", type=int, default=0, help="first rounds in which flat does not count (default 0)")
    p.add_argument("--max-rounds", type=int, help="budget in rounds")
    p.add_argument("--lower-is-better", action="store_true")
    argv = sys.argv[1:]
    # argparse takes a value such as -120,-90 for an option, so join it to --scores first.
    if "--scores" in argv[:-1]:
        i = argv.index("--scores")
        argv[i:i + 2] = [f"--scores={argv[i + 1]}"]
    a = p.parse_args(argv)
    try:
        scores = [float(x) for x in a.scores.split(",")]
        decision, reason, best = verdict(scores, a.min_gain, a.patience, a.warmup, a.max_rounds, a.lower_is_better)
    except ValueError as e:
        sys.exit(f"error: {e}")
    where = f"round {best}" if best else "starting point"
    print(f"{decision}: {reason} | best: {where} ({scores[best]})")


if __name__ == "__main__":
    main()
