import subprocess
import sys
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).parent.parent / "skills/lean-trials/scripts"
sys.path.insert(0, str(SCRIPTS))
from verdict import verdict

NAN = float("nan")


class Verdict(unittest.TestCase):
    def check(self, scores, decision, best, **kw):
        got = verdict(scores, kw.pop("min_gain", 0.01), **kw)
        self.assertEqual((got[0], got[2]), (decision, best), got)

    def test_fault_stops_and_keeps_best(self): self.check([.60, .64, .67, NAN], "STOP", 2)
    def test_fault_stops_even_in_warmup(self): self.check([.60, NAN], "STOP", 0, warmup=3)
    def test_one_flat_round_continues(self): self.check([.60, .65, .65], "CONTINUE", 1)
    def test_two_flat_rounds_stop(self): self.check([.60, .66, .66, .655], "STOP", 1)
    def test_gain_resets_the_count(self): self.check([.60, .65, .65, .67, .67], "CONTINUE", 3)
    def test_warmup_is_not_counted(self): self.check([.60, .58, .59, .59], "CONTINUE", 0, warmup=3)
    def test_after_warmup_counts(self): self.check([.60, .58, .59, .59, .59, .60], "STOP", 0, warmup=3)
    def test_exact_threshold_counts(self): self.check([.60, .61, .62], "CONTINUE", 2)
    def test_slow_creep_adds_up(self): self.check([.60, .606, .612], "CONTINUE", 2)
    def test_recovery_after_a_flat_stretch_continues(self): self.check([.60, .70, .70, .705, .72], "CONTINUE", 4)
    def test_budget(self): self.check([.60, .62, .64], "STOP", 2, max_rounds=2)
    def test_lower_is_better(self): self.check([1.0, .8, .7], "CONTINUE", 2, lower_is_better=True)
    def test_start_only(self): self.check([.60], "CONTINUE", 0)
    def test_bad_input(self):
        for args in (([], .01), ([NAN], .01), ([.6], 0)):
            with self.assertRaises(ValueError): verdict(*args)

    def test_bad_settings(self):
        for kw in ({"min_gain": NAN}, {"min_gain": float("inf")}, {"min_gain": .01, "max_rounds": 0}):
            with self.assertRaises(ValueError, msg=kw): verdict([.6, .7], **kw)

    def test_tiny_scale_flat_is_flat(self): self.check([1e-8, 1e-8, 1e-8], "STOP", 0, min_gain=1e-10, lower_is_better=True)
    def test_large_scale_threshold(self): self.check([1e9 + .1, 1e9 + .2], "CONTINUE", 1, min_gain=.1)

    def test_budget_is_named_before_flat_as_in_the_table(self):
        self.assertIn("budget", verdict([.60, .60, .60], .01, max_rounds=2)[1])


class CommandLine(unittest.TestCase):
    def run_it(self, *args):
        return subprocess.run([sys.executable, "-B", str(SCRIPTS / "verdict.py"), *args], capture_output=True, text=True)

    def test_example_in_the_skill(self):
        r = self.run_it("--scores", "0.60,0.65,0.65", "--min-gain", "0.01")
        self.assertEqual(r.stdout.strip(), "CONTINUE: flat for 1 of 2 rounds | best: round 1 (0.65)")

    def test_negative_first_score(self):
        for args in (["--scores", "-120,-90.5"], ["--scores=-120,-90.5"]):
            r = self.run_it(*args, "--min-gain", "5")
            self.assertEqual(r.stdout.strip(), "CONTINUE: improving | best: round 1 (-90.5)", r.stderr)

    def test_large_score_is_not_rounded(self):
        self.assertIn("(1234567.0)", self.run_it("--scores", "1234567", "--min-gain", "1").stdout)


if __name__ == "__main__":
    unittest.main()
