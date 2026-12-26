# Anonymous Bell Distillation

**Can two laboratories recover entanglement after they lose track of which qubits were paired?** Yes. With a 25% phase-flip probability on each of Bob's qubits, a large shuffled batch still yields **0.374454 ebits** on average in the many-batch limit. Even a small second type of error changes the answer.

Alice and Bob receive $`n`$ Bell pairs. Bob's list is shuffled independently in every batch. Each of his qubits first suffers a phase flip with fixed probability $`(1-q)/2`$, where $`0\lt q\lt1`$, and then an unflagged replacement by the maximally mixed state with probability $`p_n`$. No corresponding slot numbers or error records survive.

## What if a helper can name a few addresses?

Keep every input pair unencoded. With phase flips at $`1/8`$, replacements at $`1/5`$ and a fresh uniform shuffle, a helper sees the permutation and has $`\lfloor\sqrt n\rfloor`$ messages per batch. The best two-way yield is **of order $`1/\sqrt n`$ ebits per supplied batch**. A helper can name one mate exactly on a small fraction of batches. Reporting a balanced bin of that mate every time gives only exponentially small yield, as does silence.

The [address and bin comparison](science/addresses.md) accounts for every output qubit, including those outside the reported bin. [Entanglement Matching Metadata](https://github.com/GoGoKo699/Entanglement-Matching-Metadata) uses our bound on the unannounced state to [control every stochastic message](https://github.com/GoGoKo699/Entanglement-Matching-Metadata/blob/efb6857400ba59ce5a5223ba919915b17e5c8508/science/noisy.md). The helper gets no feedback and cannot pool budgets. The laboratories can process batches together.

## What changes if Alice can encode?

With a phase-flip probability of $`1/8`$ and an unflagged replacement probability of $`1/5`$, the yield from unencoded Bell pairs vanishes. Let Alice replace some travelling halves by clean zeros and apply a joint unitary to the travellers. The critical clean fraction is then **14.759482%** (rounded), with vanishing yield at equality.

The [polarized-spin protocol](science/polarized.md) derives the spin probabilities and shows how two adjacent levels restore a positive rate. At spin $`n/4`$ it keeps about **69.96%** of supplied batches with limiting Bell fidelity **0.5222**. [Shuffled Qubit Purity Threshold](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold) proves the [preparation cost and converse](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/d3513cf99bd541751ed1243ccc8e061615f060c9/science/unflagged.md) for every encoder, even when Bob sorts by output spin.

## When does keeping the slot order help?

Keep the same noise and allow one clean zero per five travellers. A fresh hidden set of positions stays fixed, and the rest are uniformly shuffled. With **45% pinned**, a deliberate second shuffle already gives the optimal order of growth, a positive constant in ebits per batch. With **49% pinned**, leaving some Bell pairs untouched and biasing the remaining travellers toward zero gives a linear yield.

The [two protocols](science/routing.md) meet at a boundary of about **48.0894%**. The yield stays bounded at the exact boundary. [Shuffled Qubit Purity Threshold](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/d3759c2d5345c623b812692a3e9c602ce8ed8d14/science/routing.md) controls the polarization available to any encoder. [Partial Shuffle Entanglement](https://github.com/GoGoKo699/Partial-Shuffle-Entanglement/blob/fd8e32edc023a8e1f7290898e2054347d6e13f60/science/routing.md) bounds the whole delivered batch even when the laboratories use all the slot information.

## Without an encoder, the expected replacement count decides survival

Write $`D_n`$ for distillable ebits **per supplied batch** using local operations and two-way classical communication. Take the limit of many independent batches at each size before increasing the size.

| Mean replacements | Large-batch yield |
| --- | --- |
| $`np_n\to0`$ | Converges to a finite, strictly positive constant $`C(q)`$ |
| $`np_n=O(1)`$ | Stays bounded away from zero, even for a large fixed mean |
| $`np_n\to\infty`$ | Goes to zero, even if the replacement fraction vanishes |

The [threshold theorem](science/recovery.md) gives both implications, including oscillating sequences. The [critical-window calculation](science/critical.md) gives the exact limiting logarithmic negativity, an upper bound on the yield. The optimal two-way yield at a fixed positive mean is open here.

## Why phase flips and replacements differ

A phase flip preserves equality of the two counts of ones. The laboratories can exploit coherence between neighboring counts without identifying a single original pair. A replacement can change the count, so the task becomes distinguishing a genuine shared transition from an accidental mismatch.

Each laboratory reads its total spin, then compresses two adjacent magnetic levels into a qubit. The parties keep matching intervals with sufficiently strong transverse correlations and distill the accepted pairs. [The protocol](science/recovery.md) counts every failure.

For example, with 32 pairs, phase-flip probability 25% and two expected replacements, a [specific filter](verification/README.md) accepts **3.69%** of batches. Its accepted qubits have Bell fidelity **0.6010**, above the distillation threshold of one half. The acceptance probability and fidelity describe the filter before recurrence and hashing.

## Read and reproduce

* [Scientific account](science/README.md) covers the spin reduction, entropy limit, converse, recovery and decay exponent.
* [Learning guide](learning/README.md) connects the background to [30 milestones](learning/MILESTONES.md).
* [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) identify the pure-pair precedent and imported tools.
* [Verification](verification/README.md) compares direct permutation averages, spin blocks and limiting integrals. The [reader index](llms.txt) maps questions to files.

With Python 3.10 or newer, from the repository root in a fresh environment, run

```sh
python -m pip install -r verification/requirements.txt
python -B verification/check.py
python -B verification/direct_check.py
python -B verification/finite_check.py
python -B verification/audit.py
python -B verification/check_routing.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
