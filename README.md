# ORBIT Theory

**Organisation Â· Reachability Â· Being Â· Intent Â· Telos**

*How can a group pursue a purpose when it has yet to discover the work, the people or even the distinctions that matter?*

A librarian can open the same musical score from two catalogue entries. Has the library preserved it against the loss of either disk?

One possible library has two copies. Another has two names for one copy. Both pass the librarian's check. The most valuable contribution an agent can make here might be a question. **Where does each name lead?**

ORBIT is an open proposal about agency and collective intelligence. Its starting point is the relationship between **intent, being and telos** (IBT). Reachability asks which transformations are possible. Organisation asks how the agents capable of those transformations find one another and change how they work. The five terms form a vocabulary. There is no prescribed sequence of stages.

[Read the theory](THEORY.md) Â· [Run the example](#try-the-two-libraries) Â· [Apply it to a group](PRACTICE.md) Â· [Challenge it](#what-would-change-our-minds)

## Where are we up to?

Here is one answer for the fictional library, just after tracing the two names.

> We want the score to remain readable after either disk fails. Both catalogue names lead to disk A. Losing A loses the score. We learned this without moving a byte. A reader and a writer together can place a copy on B. An independent reader can then try both losses. Whether the copy survives a shared building failure remains outside this claim.

That paragraph conveys a purpose, a state, a discovery, a feasible move and the limits of the evidence. A group may compress it to one sentence or replace it with a demonstration.

| Question | What the library teaches |
| --- | --- |
| What exists? | A catalogue entry, a physical copy and evidence of recovery are three different things. |
| What could exist? | A collaborator with a new capability can make a previously unavailable repair feasible. |
| What is intended? | The librarian can choose to copy the score. The write may still fail. |
| What would fulfil the purpose? | Recovery must work under each of the two specified losses. The implementation is open. |
| What has changed? | Learning, repairing, verifying and widening the purpose have different consequences. |

## Try the two libraries

Use Python 3.10 or later. The example uses only the standard library, keeps both disks in memory and performs no real storage operations.

```sh
python orbit.py
python -m unittest -v
```

[The model](orbit.py) constructs both possible worlds. The same public observation gives **UNKNOWN**. An examination of the failed case gives **FAIL**. A successful repair changes that world. Until an independent recovery trial, the earlier evidence cannot certify the new state. The last trial gives **PASS** for the two registered losses only.

### Which observation would settle it?

Initially the catalogue is compatible with AA, AB, BA and BB. A successful recovery without A leaves BB possible. A successful recovery without B leaves AA possible. To guarantee an answer in advance using only those trials, the group needs both. A single failed recovery already rules out the purpose.

After tracing AA and attempting the specific repair, the only possibilities in this model are AA and AB. Losing A distinguishes them. Losing B tells us nothing new. The demonstration still runs both required recovery trials. A useful diagnostic and the evidence a patron asked for can differ.

The program finds every pair of worlds that disagree about the purpose. A check covers a pair if its readings differ between the two worlds. The same small search that finds teams covering the required abilities now finds sets of checks covering all disputed pairs. Each returned set is sufficient and loses that property if any member is removed. It need not be the cheapest. No solution means some pair remains indistinguishable. A solution containing zero checks means the answer is already settled.

This argument assumes deterministic, accurate readings on an unchanged state. Each simulated loss starts from a fresh copy. The search enumerates subsets and is intended for small examples.

[The tests](test_orbit.py) check all four placements, alternative teams, failed attempts, missing evidence, changed scope and the difference between a true result and a justified belief. They exercise a small example. General claims about intelligence, efficiency or human behaviour remain open.

## What would change our minds?

Try a rival explanation. Perhaps a single generalist with both capabilities would do as well as the group. The example admits that case. Perhaps more catalogue entries are a useful proxy for recovery. The two libraries refute the universal version of that claim. Perhaps reorganising is harmful when it interrupts the only reader. [The practice note](PRACTICE.md) offers ways to distinguish these possibilities.

Contributions are welcome. A particularly useful contribution is a small pair of cases that look identical under the current description yet require different answers. Show what the observer could know, what distinguishes the cases and which conclusion needs revising.

## Related work

[Coordinator Z](https://github.com/45ck/coordinator-z) is a separate open-source controller with an outcome, a survey and revisable work. ORBIT can be used to examine that pattern or a group with no permanent controller. Neither project requires the other.

The text and code in this repository are available under the [MIT licence](LICENSE).
