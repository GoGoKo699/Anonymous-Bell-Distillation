# From permutation symmetry to recoverable Bell pairs

Two laboratories lose the correspondence between their lists of qubits. What can they still do with the lists as quantum systems? A useful starting example is a batch of two Bell pairs. Bob can receive the original order or the swapped order. Either way the counts of ones agree when there are only phase errors. Reading both counts would reveal this agreement while destroying coherence between the possible counts.

The [30 questions in the milestone map](MILESTONES.md) trace that example into the [main results and proofs](../science/README.md). The background is John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/) (Cambridge University Press, 2018). Three parts of the book supply the definitions below. The project adds a particular noise model, the limiting calculation and an explicit recovery procedure.

## One copy and one rate

In **§6.2.2**, the repeated resource in a distillation problem is a bipartite state. Here that state is $`\rho_n(q,p_n)`$, the mixed state of an **entire batch** after the noise and the unrecorded shuffle. The textbook's asymptotic copy count becomes the number of independent batches, denoted by $`M`$ in the [model](../science/model.md). The batch size $`n`$ stays fixed while that count grows. The distillable entanglement of the batch is $`D_n(q,p_n)`$, in ebits per supplied batch.

The laboratories know the bases and the noise probabilities. They have quantum storage, local operations and two-way classical communication. They receive neither a noise record nor the original matching. The source fixes the input Bell pairs, and each new batch has fresh randomness. A reused matching would allow information from one batch to help label another.

For example, a filter accepting five batches in a hundred still charges all hundred to the rate. The accepted qubits need further processing. The [quota argument](../science/recovery.md#from-successful-qubits-to-a-rate) converts random yields into a prescribed output length with vanishing probability of a shortage.

## An invariant operator can occupy several spin sectors

In **§7.1**, a permutation acts on tensor factors. For a density operator it acts by conjugation. In the two-qubit example, swapping the qubits changes the sign of the singlet vector but fixes its projector. A permutation-invariant density operator can therefore have weight on the singlet as well as the symmetric triplet.

For a longer list, the [spin decomposition](../science/model.md#local-spin-flags) assigns Alice a spin label $`j`$ and Bob a label $`k`$. A weight $`w`$ counts ones, and the corresponding magnetic level is $`m=w-n/2`$. In the two-qubit triplet the levels are minus one, zero and one. The singlet has only the middle level. A spin measurement can distinguish the sectors without resolving the triplet's three levels.

The additional step is to use the symmetry of the original identical pairs to turn Bob's shuffle into two independent local permutation averages. This leaves a mixed multiplicity register for each spin label. Discarding these registers preserves the useful state. The [coefficient calculation](../science/basis.md) then finds the amplitude of each surviving transition, including the multiplicity in the weight of the block.

## Partial transpose and a one-pair diagnostic

In **Definition 6.39**, choose Bob's system as the transposed factor. The project denotes this operation by $`\Gamma`$. For one pair it sends the coherence $`|00\rangle\langle11|`$ to $`|01\rangle\langle10|`$. In the [one-pair matrix](../science/model.md#why-the-shared-count-matters), the corresponding two-by-two block after transposition has equal diagonal entries $`p/4`$ and off-diagonal entries $`q(1-p)/2`$. At $`q=1/2`$ its smaller eigenvalue is negative precisely for $`p\lt1/2`$.

That single-pair calculation says little about the rate after shuffling many pairs. For instance, $`p_n=1/\sqrt n`$ eventually gives a negative eigenvalue for each pair before shuffling at the same $`q`$. Yet the shuffled yield tends to zero because the expected number of replacements diverges. The [many-pair calculation](../science/critical.md) groups transposed entries by total weight, includes both parities and sums their trace norms before taking a logarithm.

## What connects the three definitions?

At zero replacement the common weight gives a special form of the state. The [entropy proof](../science/entropy.md) matches hashing to a separable comparison and controls errors as the block dimensions grow. Its Gaussian relative angle describes the limiting matrix coefficients. The laboratories never measure a Gaussian angle.

With a finite expected number of replacements, the same coefficients identify a region where the partial transpose has excess trace norm. The [recovery protocol](../science/recovery.md) uses adjacent levels in that region to produce qubits of Bell fidelity above one half. For two expected replacements and $`q=1/2`$, the example in that proof accepts about five percent of large batches with conditional fidelity about 0.603. These numbers illustrate the distinction between acceptance, fidelity and final yield.

The [endpoint arguments](../science/rates.md) recover the exact value for vanishing expected replacements and a decay exponent when the fixed mean grows after the large-size limit. The exact optimal yield at a fixed positive mean remains open.
