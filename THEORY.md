# What can a purpose organise?

A purpose can be precise while the means of achieving it remain unknown. Even the set of things worth asking about may be incomplete. The question behind ORBIT is whether independent agents can use a shared purpose to discover the missing distinctions, the work and the organisation that work calls for.

This is a proposed vocabulary and a collection of conditional arguments. The symbols describe different aspects of the same process. They supply no general law that groups become intelligent, converge or share values.

## Being and the limits of observation

Let $s$ be a state in a space $S$. An observer $i$ receives an observation $o_i=h_i(s)$ and may form a belief $B_i$ that turns out to be wrong. An ordered history $H_i$ contains only observations and messages available to that observer before a choice. A report about an earlier event can arrive after the choice.

For a fixed model and reliable observations, write $K_i(H_i)$ for the set of current worlds compatible with that history. It is an analyst's representation of uncertainty. The agent may imagine fewer worlds, entertain impossible ones or disagree with the analyst about the model. No observer is assumed to read $s$ directly.

In the library let $s=(d_1,d_2)$ with each entry on A or B. Seeing both names open gives the same observation in AA, AB, BA and BB. Learning that both names lead to A rules out three worlds without changing either entry.

## Telos and the power to choose it

Let a purpose at revision $v$ have a criterion $\Phi_v$ and a set of satisfying states

$$
Z_v=\{s\in S : \Phi_v(s)\}.
$$

In the example $\Phi_v$ requires at least one readable entry after each single disk loss. AB and BA both qualify. A purpose about a process, such as preserving access throughout a move, needs a predicate on histories or an explicit record of prior violations. A good final state can hide an earlier loss.

A goal expresses a judgement about what ought to exist. Observations can reveal that its expression is inadequate. They cannot settle by themselves whose interests matter. If a patron cares about preserving annotations, the librarian can propose a revised purpose. Keep the original result, record the changed requirement and ask who can authorise it. Distinguish competing ends from competing means.

## Intent and agency

For agent $i$, an orientation to an end can depend on belief, local goals $G_i$, capability $C_i$ and the understood purpose $Z_v$.

$$
I_i=f_i(B_i,G_i,C_i,Z_v),\qquad a_i\in F_i(H_i,I_i).
$$

$F_i$ contains actions the agent considers feasible. It can include waiting, declining, asking for help and questioning the premise. This expression leaves the choice rule open. A particular behavioural model must specify how it chooses. An intention to preserve the score can lead to a request for a copy. An attempted write can fail. A sound copy can exist even if nobody checked it. Record those distinctions whenever they change the answer.

## Potentiality and reachability

Given a model $M$, a set of authorised actions and a resource allowance $b$, let $R_{M,b}(s)$ contain states attainable from $s$ by at least one permitted history within that allowance. Include the empty history. Under uncertainty, distinguish a possible path from a policy that succeeds for every compatible world. Seeing that every world has some solution does not tell an uninformed agent which solution to choose.

Three changes often look alike.

1. **Discovery** reveals a path already present. An agent learns that another disk exists.
2. **Capability** changes the actions available. An owner grants access to a writer, enabling a copy under a new permission set.
3. **Invention** changes what the model can express. A new encoding can require a new state space. Compare old and new possibilities through a shared observable, such as recoverable works, before claiming an expansion.

There is a subtle trap here. In a fixed transition system with unrestricted finite paths, if $s'$ is reachable from $s$, then $R(s')\subseteq R(s)$. Concatenating the path to $s'$ with any path from it proves the inclusion. Even inventing a tool was already on some path if that invention was inside the model.

The useful question is **what became attainable under which conditions?** Compare one further action from AA with read access alone against one further action with both read and write access. The first cannot produce AB. The second can. Keep the state, action allowance and outcome definition fixed and identify the altered capability. Access can also be withdrawn.

## Becoming and learning

Write the realised transition and subsequent learning separately.

$$
s'=T_M(s,a,x),\qquad B_i'=L_i(B_i,a_i,h_i(s'),m_i).
$$

Here $a$ is the joint attempt, $x$ covers external conditions and $m_i$ is the information that actually reached the agent. Someone who missed the write may still believe the library has a single copy. Another agent can discover a shared failure without moving any data. These equations leave both dynamics and learning open to rival explanations.

Once action can change the state, carry candidate worlds forward through all plausible outcomes before filtering on new evidence. Simply intersecting beliefs across a write can eliminate the real world. A new model or an unreliable report may also require reopening excluded possibilities.

## Organisation and collective intelligence

Represent an organisation as a changing graph $G=(A,E)$ of agents and their relationships. An edge can carry a message, a dependency or a grant of authority. Those are distinct relations. Membership, specialisation and the graph itself can change as a consequence of action.

$$
G' = H(G,\text{local histories},\text{joint attempts},\text{constraints}).
$$

A librarian who can read can seek someone who can write. A third person can test recovery independently. A generalist may already possess both production capabilities. No headcount or permanent role follows from the aim. A capability shared across two people only helps when they can actually coordinate. Giving two readers the same faulty catalogue does not create independent evidence.

An important research question is when local attempts produce a joint capability unavailable to each participant acting alone under matched conditions. A rival account attributes the improvement to added resources. Give a generalist the same resources, vary communication independently and retain failed handoffs. A group may instead obstruct itself or silently optimise for a shared but wrong proxy.

## What warrants an answer?

For a fixed scope and a nonempty set $K$ of compatible worlds, use the following convention.

| Condition | Answer about the purpose |
| --- | --- |
| Every world in $K$ satisfies $\Phi_v$ | PASS |
| Every world in $K$ violates $\Phi_v$ | FAIL |
| Both kinds remain | UNKNOWN |
| $K$ is empty | Inconsistent evidence or model. Withhold a grade. |

An empty set of required challenges is an invalid specification here. Missing observations need not mean failure. In the finite example an unobserved loss stays open unless the remaining evidence already settles the question.

**Indistinguishability.** Suppose $h(s_1)=h(s_2)$ but $\Phi_v(s_1)\ne\Phi_v(s_2)$. Any deterministic answer using only $h$ has the same value in both states, so no such binary answer can be correct in both. A random answer cannot be certainly correct in both either. Seek an observation that separates the worlds, choose a move acceptable in both, or withhold the disputed judgement.

## Progress without a universal score

A useful comparison describes what changed in the world, what became justified, what became feasible, what was lost and which purposes are better served. These changes can point in different directions. Within an unchanged reliable model and a fixed state, a strict reduction of the compatible set rules out possibilities. It can turn optimism into justified failure. The score was vulnerable all along.

Where parties disagree over the value of a trade, preserve both positions. There may be no defensible ordering of two candidate futures. The strongest answer to “where are we up to?” may be the smallest unresolved difference between them.

[Try this reasoning in a group](PRACTICE.md) · [Inspect the finite example](orbit.py)
