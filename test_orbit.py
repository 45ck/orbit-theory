import unittest

from orbit import (DISKS, LOSSES, WORLDS, Trial, assess, catalogue, compatible,
                   fulfils, minimal_teams, repair, survives)


class Library(unittest.TestCase):
    def setUp(self):
        self.people = {"Ada": {"read"}, "Bo": {"write"}, "Cy": {"observe"}}
        self.makers = {"Ada", "Bo"}
        self.aa = ("A", "A")
        self.ab = ("A", "B")

    def test_same_catalogue_different_answers(self):
        self.assertEqual({catalogue(s) for s in WORLDS}, {(True, True)})
        self.assertEqual(len(WORLDS), 4)
        for a, b in WORLDS:
            self.assertEqual(fulfils((a, b)), a != b)
        self.assertEqual(assess(WORLDS), "UNKNOWN")
        self.assertEqual(assess({self.aa}), "FAIL")
        self.assertEqual(assess({self.ab}), "PASS")

    def test_no_world_or_no_purpose(self):
        with self.assertRaises(ValueError):
            assess(set())
        with self.assertRaises(ValueError):
            assess(WORLDS, set())

    def test_coalitions_are_inclusion_minimal(self):
        self.assertEqual(minimal_teams(self.people), (self.makers,))
        self.people["Dev"] = {"read", "write"}
        self.assertEqual(minimal_teams(self.people), ({"Dev"}, self.makers))
        self.assertEqual(minimal_teams({"Ada": {"read"}}), ())

    def test_reader_cannot_copy(self):
        with self.assertRaises(PermissionError):
            repair(self.aa, self.people, {"Ada"}, succeeds=True)

    def test_intent_outcome_and_observation(self):
        for s in WORLDS:
            failed = repair(s, self.people, self.makers, succeeds=False)
            fixed = repair(s, self.people, self.makers, succeeds=True)
            self.assertEqual(failed, s)
            self.assertEqual(fixed[0], s[0])
            self.assertTrue(fulfils(fixed))
            self.assertEqual(assess({failed, fixed}), "PASS" if fulfils(s) else "UNKNOWN")
            for actual in {failed, fixed}:
                trials = [Trial(1, "Cy", loss, survives(actual, loss)) for loss in LOSSES]
                possible = compatible({failed, fixed}, trials, 1, self.makers)
                self.assertEqual(possible, {actual})

    def test_one_success_is_inconclusive_one_failure_decisive(self):
        for result, expected in [(True, "UNKNOWN"), (False, "FAIL")]:
            trial = Trial(1, "Cy", frozenset({"B"}), result)
            self.assertEqual(assess(compatible(WORLDS, [trial], 1, self.makers)), expected)
        self.assertEqual(assess(compatible(WORLDS, [], 1, self.makers)), "UNKNOWN")

    def test_stale_and_self_review(self):
        for revision, name in [(0, "Cy"), (1, "Ada"), (1, "")]:
            with self.assertRaises(ValueError):
                compatible(WORLDS, [Trial(revision, name, frozenset({"B"}), True)],
                           1, self.makers)

    def test_contradiction(self):
        trials = [Trial(1, "Cy", frozenset({"A"}), value) for value in (True, False)]
        with self.assertRaises(ValueError):
            assess(compatible(WORLDS, trials, 1, self.makers))

    def test_changed_purpose(self):
        broader = LOSSES | {frozenset(DISKS)}
        self.assertEqual(assess({self.ab}, broader), "FAIL")
        self.assertEqual(assess({self.ab}), "PASS")


if __name__ == "__main__":
    unittest.main()
