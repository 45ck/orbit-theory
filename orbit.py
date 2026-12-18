from dataclasses import dataclass
from itertools import combinations, product

World = tuple[str, str]
DISKS = ("A", "B")
WORLDS = frozenset(product(DISKS, repeat=2))
LOSSES = frozenset(frozenset([disk]) for disk in DISKS)


def catalogue(world: World):
    return tuple(disk in DISKS for disk in world)


def survives(world: World, loss: frozenset[str]):
    return any(disk not in loss for disk in world)


def fulfils(world, losses=LOSSES):
    if not losses:
        raise ValueError("Specify at least one loss")
    return all(survives(world, loss) for loss in losses)


def assess(worlds, losses=LOSSES):
    answers = {fulfils(world, losses) for world in worlds}
    if not answers:
        raise ValueError("No compatible world. Reconsider the evidence or model")
    if len(answers) == 2:
        return "UNKNOWN"
    return "PASS" if answers.pop() else "FAIL"


def minimal_teams(abilities, needed=frozenset({"read", "write"})):
    found = []
    names = sorted(abilities)
    for size in range(len(names) + 1):
        for members in combinations(names, size):
            team = frozenset(members)
            if any(previous <= team for previous in found):
                continue
            if needed <= set().union(*(abilities[name] for name in team)):
                found.append(team)
    return tuple(found)


def repair(world: World, abilities, team, *, succeeds: bool):
    if not {"read", "write"} <= set().union(*(abilities[name] for name in team)):
        raise PermissionError("A reader and a writer must be available")
    if not succeeds:
        return world
    first, _ = world
    return first, next(disk for disk in DISKS if disk != first)


@dataclass(frozen=True)
class Trial:
    revision: int
    witness: str
    loss: frozenset[str]
    recovered: bool


def compatible(worlds, trials, revision, makers):
    remaining = set(worlds)
    for trial in trials:
        if trial.revision != revision or trial.witness in makers or not trial.witness:
            raise ValueError("Need a separate witness for the current revision")
        remaining = {s for s in remaining if survives(s, trial.loss) == trial.recovered}
    return remaining


def demo():
    world = ("A", "A")
    prior = {s for s in WORLDS if catalogue(s) == catalogue(world)}
    print("Both entries open.", assess(prior))
    known = {world}
    print("Trace both entries to A.", assess(known))
    abilities = {"Ada": {"read"}, "Bo": {"write"}, "Cy": {"observe"}}
    team, = minimal_teams(abilities)
    print("Possible team for the copy:", " + ".join(sorted(team)))
    actual = repair(world, abilities, team, succeeds=True)
    possible = {repair(s, abilities, team, succeeds=ok)
                for s in known for ok in (False, True)}
    print("Copy attempted. Outcome unseen.", assess(possible))
    trials = [Trial(1, "Cy", loss, survives(actual, loss))
              for loss in sorted(LOSSES, key=sorted)]
    for trial in trials:
        print("Without disk", *trial.loss, "recovered:", trial.recovered)
    observed = compatible(possible, trials, 1, team)
    print("Both single losses tested.", assess(observed))
    print("Also require survival of joint loss.",
          assess(observed, LOSSES | {frozenset(DISKS)}))


if __name__ == "__main__":
    demo()
