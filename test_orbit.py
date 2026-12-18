import unittest
from itertools import combinations

from orbit import (DISKS, LOSSES, WORLDS, Trial, assess, catalogue, compatible,
                   disputed_pairs, fulfils, minimal_checks, minimal_teams, repair,
                   survives)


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

    def test_disagreement_is_about_the_purpose(self):
        self.assertEqual(len(disputed_pairs(WORLDS)), 4)
        self.assertIn((self.aa, self.ab), disputed_pairs(WORLDS))
        self.assertEqual(minimal_checks(WORLDS, {"catalogue": catalogue}), ())
        self.assertEqual(minimal_checks({self.ab, ("B", "A")}, {}), (frozenset(),))
        self.assertEqual(minimal_checks(WORLDS, {}, LOSSES | {frozenset(DISKS)}),
                         (frozenset(),))
        with self.assertRaises(ValueError):
            minimal_checks([], {})
        with self.assertRaises(ValueError):
            minimal_checks(WORLDS, {}, set())

    def test_all_minimal_alternatives_survive(self):
        probes = {"first": lambda s: s[0], "second": lambda s: s[1],
                  "same disk": lambda s: s[0] == s[1], "catalogue": catalogue}
        self.assertEqual(minimal_checks(WORLDS, probes),
                         ({"same disk"}, {"first", "second"}))

    def test_loss_checks_against_direct_observation_groups(self):
        probes = {disk: (lambda s, d=disk: d in s) for disk in DISKS}
        for size in range(1, 5):
            for worlds in combinations(sorted(WORLDS), size):
                sufficient = []
                for count in range(3):
                    for chosen in combinations(DISKS, count):
                        groups = {}
                        for a, b in worlds:
                            signature = tuple(d in (a, b) for d in chosen)
                            groups.setdefault(signature, set()).add(a != b)
                        if all(len(labels) == 1 for labels in groups.values()):
                            sufficient.append(frozenset(chosen))
                expected = {s for s in sufficient if not any(t < s for t in sufficient)}
                self.assertEqual(set(minimal_checks(worlds, probes)), expected)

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
