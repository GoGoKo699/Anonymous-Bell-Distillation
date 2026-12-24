# Anonymous Bell Distillation

**Can two laboratories recover entanglement after they lose track of which qubits were paired?** Yes. With a 25% phase-flip probability on each of Bob's qubits, a large shuffled batch still yields **0.374454 ebits** on average in the many-batch limit. Even a small second type of error changes the answer.

Alice and Bob receive $`n`$ Bell pairs. Bob's list is shuffled independently in every batch. Each of his qubits first suffers a phase flip with fixed probability $`(1-q)/2`$, where $`0\lt q\lt1`$, and then an unflagged replacement by the maximally mixed state with probability $`p_n`$. No corresponding slot numbers or error records survive.

## The expected number of replacements decides survival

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
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
