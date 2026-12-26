# From permutation symmetry to recoverable Bell pairs

Two laboratories lose the correspondence between their lists of qubits. What can they still do with the lists as quantum systems? A useful starting example is a batch of two Bell pairs. Bob can receive the original order or the swapped order. Either way the counts of ones agree when there are only phase errors. Reading both counts would reveal this agreement while destroying coherence between the possible counts.

The [30 questions in the milestone map](MILESTONES.md) trace that example into the [main results and proofs](../science/README.md). The background is John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/) (Cambridge University Press, 2018). Start with the fixed Bell source in the first three sections below. Then [change the preparation](../science/polarized.md) and see why the same channel can admit a different recovery protocol.

## One copy and one rate

In **§6.2.2**, the repeated resource in a distillation problem is a bipartite state. Here that state is $`\rho_n(q,p_n)`$, the mixed state of an **entire batch** after the noise and the unrecorded shuffle. The textbook's asymptotic copy count becomes the number of independent batches, denoted by $`M`$ in the [model](../science/model.md). The batch size $`n`$ stays fixed while that count grows. The distillable entanglement of the batch is $`D_n(q,p_n)`$, in ebits per supplied batch.

The laboratories know the bases and the noise probabilities. They have quantum storage, local operations and two-way classical communication. They receive neither a noise record nor the original matching. In the original model the source supplies only Bell pairs, and each new batch has fresh randomness. A reused matching would allow information from one batch to help label another.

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

## What if Alice can prepare clean qubits?

Take a phase-flip probability of $`1/8`$, hence $`q=3/4`$, and a replacement probability of $`1/5`$. With only Bell halves travelling, even a unitary on them can be transferred to the reference by the maximally entangled state identity used in Watrous **§6.3.1**. The expected number of replacements grows as $`n/5`$, so this source has vanishing yield.

In the [encoded experiment](../science/polarized.md), Alice may instead use up to $`r`$ clean zeros in each preparation, keeping references for the other slots. Her unitary acts only on the travelling qubits. This changes which spin spaces she can fill. Repeat the two-level test with input spin $`j`$ close to $`sn/2`$ and use the **two highest magnetic levels along x**. Bob can still read his total spin. He rejects spin zero and keeps the top two levels in each other spin when that projection succeeds.

Use the one-pair diagnostic again. After dividing the pooled state by its 00 population, call the mismatch populations $`b,d`$ and the 00-to-11 coherence $`h`$. The sign of $`bd-h^2`$ now distinguishes the two probes. It is positive at $`s=2/5`$ and negative at $`s=1/2`$. Between them, try $`s=0.445`$. The raw Bell fidelity is about 0.499585. Alice can attenuate one amplitude by $`\sqrt{b/d}`$, equalizing the mismatch populations and lifting the fidelity to about 0.500235. Count the failures of this additional filter.

After recurrence and hashing, this gives a positive rate whenever $`s\gt4/9`$ is fixed and the limiting clean fraction strictly exceeds the cost $`1-h_2((1+s)/2)`$. A failed pooled test leaves open a strategy that selects individual output spins. The [full spin bound](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/d3513cf99bd541751ed1243ccc8e061615f060c9/science/rotation-bound.md) keeps all these outcomes, using the completely bounded trace norm of Watrous **§3.3** to include arbitrary references. Together with [spin counting](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/d3513cf99bd541751ed1243ccc8e061615f060c9/science/unflagged.md), it gives a critical clean fraction of $`1-h_2(13/18)`$. The optimal yield vanishes at equality and has positive lower limit above it.

## Should Bob ever discard useful labels?

Keep this noise, allow $`\lfloor n/5\rfloor`$ clean zeros and pin $`\lceil fn\rceil`$ hidden positions before shuffling the rest. Use Watrous **§7.1** twice. First compose any hidden permutation with Bob's independent uniform permutation. The result is uniform, so [deliberate reshuffling](../science/routing.md#deliberately-reshuffling) guarantees a constant positive yield. Then keep the labels and compute the probability that one traveller returns to its own slot. In the ten-slot example with five pins, the answer is $`0.6`$. A traveller outside the pinned set can still come home by chance.

The [probe construction](../science/routing.md#keeping-the-labels-above-the-boundary) leaves some Bell pairs untouched and prepares the other travellers on a fixed Hamming weight. Return to Watrous **Definition 6.39**. At 49% pinned a biased wrong arrival can make the middle transpose determinant negative even when an unbiased one would fail. Why does processing probe lists separately work when positions are correlated? In **§6.2.2** the number of copies diverges at fixed batch size. Use the [joint error bound](../science/routing.md#distilling-correlated-probes) before increasing that size. At 45% the [whole-batch converse](../science/routing.md#why-the-boundary-includes-equality) excludes an unbounded gain even if the laboratories retain the labels.

[Work through the 30 questions](MILESTONES.md) · [Read the encoded recovery proof](../science/polarized.md)

## Eight possible places for one partner

In Watrous Chapters 2 and 6 a channel can be tested on half a Bell pair, and transposition can detect an obstruction to distillation. Imagine one noisy partner uniformly hidden in eight positions. The other seven qubits are independent and maximally mixed. Bob receives all eight. Testing just the first slot would discard most of his system.

Instead take the partial transpose of the whole reference and list state. Adding the eight spins gives maximum spin four. Coupling that spin to the reference gives a lowest interaction eigenvalue of minus ten in Pauli units. A shrinkage of four fifths reduces the scaled minimum to $`1-(4/5)(10/8)=0`$. With seven positions it is negative before the additional phase noise. The Choi test upgrades positivity to an assertion about any reference, including inputs entangled across several lists.

Where do seven mixed qubits come from if every original qubit belonged to a Bell pair? Use the permutation average in Chapter 7. Inside a spin block, a representative can contain singlets entirely within Bob's laboratory. Replacing either half of one such singlet makes two mixed qubits. [The proof](../science/addresses.md) shows when these hidden groups can be inserted without changing the delivered state. The argument cannot be used after an exact address is announced. A shuffle that moves that partner would contradict the message.
