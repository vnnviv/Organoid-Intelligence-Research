"""Tests for agreement.py. Run from this folder: python -m unittest test_agreement
Ratings here are made up. Standard library only."""
import contextlib
import io
import os
import random
import sys
import unittest

import agreement as ag

HERE = os.path.dirname(os.path.abspath(__file__))


def ratings(seed=1, papers=20, items=7, ai_error=0.15, ai_wrong_answer=None):
    """Two humans and an AI around a shared true score. ai_wrong_answer replaces the AI's wrong answers."""
    rng = random.Random(seed)
    near = lambda t: rng.choice([x for x in (0, 1, 2) if x != t])
    data = []
    for p in range(papers):
        for i in range(items):
            t = rng.choice((0, 1, 2))
            h1, h2 = (near(t) if rng.random() < 0.15 else t for _ in range(2))
            a = near(t) if rng.random() < ai_error else t
            if a != t and ai_wrong_answer:
                a = ai_wrong_answer
            data.append({"pid": str(p), "track": "Empirical", "item": str(i), "t": str(h1), "g": str(h2),
                         "cons": str(t), "ai1": str(a), "ai2": str(a)})
    return data


def check(data):
    return ag.proposed_checks(data, ag.by_paper(data), 300, 1, 0.15)


class Kappa(unittest.TestCase):
    def test_known_value(self):
        # observed distance 1/4; expected distance 7/8 with margins (1,1,2)/4 and (1,2,1)/4
        self.assertAlmostEqual(ag.wkappa([(0, 0), (1, 1), (2, 2), (2, 1)]), 1 - (1 / 4) / (7 / 8))

    def test_same_as_before_when_every_answer_is_a_score(self):
        p = ag.pairs_for(ratings(), "t", "ai1")
        self.assertAlmostEqual(ag.wkappa(p), ag.wkappa_all(p))

    def test_answer_parsing(self):
        self.assertEqual([ag.answer(x) for x in ("2", "1.0", " na ", "N/A", "Unclear", "?", "", None)],
                         [2, 1, "NA", "NA", "UNCLEAR", "UNCLEAR", None, None])

    def test_non_answer_is_maximum_distance(self):
        self.assertEqual([ag.dist_all(*p) for p in ((1, "NA"), ("NA", "UNCLEAR"), ("NA", "NA"), (0, 1))], [2, 2, 0, 1])


class ProposedChecks(unittest.TestCase):
    def test_good_ai_passes(self):
        self.assertTrue(check(ratings(papers=36, ai_error=0.1))["pass"])

    def test_dodging_ai_passes_the_current_test_but_not_the_proposed_one(self):
        for word in ("UNCLEAR", "NA"):
            c = check(ratings(ai_error=0.45, ai_wrong_answer=word))
            self.assertGreater(c["now"][1], -0.15)
            self.assertLess(c["all"][1], -0.15)
            self.assertFalse(c["pass"])

    def test_guessing_ai_fails(self):
        self.assertFalse(check(ratings(ai_error=2 / 3))["pass"])

    def test_noisy_humans_fail_the_floor(self):
        d = ratings()
        rng = random.Random(3)
        for r in d:
            r["t"], r["g"] = str(rng.choice((0, 1, 2))), str(rng.choice((0, 1, 2)))
        c = check(d)
        self.assertLess(c["hh"], ag.HH_FLOOR)
        self.assertFalse(c["pass"])


class Output(unittest.TestCase):
    def run_main(self, name):
        out, old = io.StringIO(), sys.argv
        sys.argv = ["agreement.py", os.path.join(HERE, "test_data", name), "--boot", "200"]
        try:
            with contextlib.redirect_stdout(out):
                ag.main()
        finally:
            sys.argv = old
        return out.getvalue()

    def test_runs_on_synthetic_and_empty_files(self):
        self.assertIn("PRIMARY TEST", self.run_main("synthetic_validation.csv"))
        self.assertIn("not enough data yet", self.run_main("empty_validation.csv"))


if __name__ == "__main__":
    unittest.main()
