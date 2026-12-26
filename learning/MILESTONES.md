# From a shuffled pair list to a distillation threshold

The first **10 background questions** go from one noisy pair to the operational meaning of a rate and the tools that bound it. Of the **20 innovation questions**, the first sixteen build the limiting law and recovery protocol for the fixed Bell source. The last four ask how clean slots and hidden routing change which qubits can be recovered.

Each heading states the question. **Requires** lists direct prerequisites. Each Watrous pointer identifies the starting concept in [the textbook][book]. The accompanying proof link locates the additional argument in this project. The [reading guide](README.md) translates between their conventions.

## Background

### M01 What changes when one Bell pair suffers a phase flip?

**Target** The two measured bits still agree. Averaging the relative sign multiplies the coherence between 00 and 11 by $`q`$.

**Role** Identify the resource left in one pair. **Connection** The diagonal alone cannot distinguish partial dephasing from complete dephasing.

**Requires** None. **Sources** [One-pair state](../science/model.md#why-the-shared-count-matters) · [Watrous §6.2.2][book]

### M02 How often does replacement actually break agreement?

**Target** Replacing Bob's qubit makes his bit independent and fair. The mismatch probability is $`p/2`$ and the coherence multiplier becomes $`q(1-p)`$.

**Role** Set the noise scale. **Connection** The number of unequal bits can be smaller than the number of replacements.

**Requires** M01. **Sources** [Noise channels](../science/model.md#why-the-shared-count-matters) · [Watrous §6.2.2][book]

### M03 Where does one coherence go under partial transpose?

**Target** Transposing Bob sends the 00-to-11 entry to the 01-to-10 block. With zero mismatches that block has eigenvalues of opposite signs whenever the coherence is nonzero.

**Role** Introduce a test for entanglement. **Connection** Mismatch populations enter the very block that carries the negative eigenvalue.

**Requires** M01, M02. **Sources** [Matched-level spectrum](../science/entropy.md#exact-rate-at-fixed-size) · [Watrous Definition 6.39][book]

### M04 What survives forgetting the order of Bob's list?

**Target** A permutation preserves Hamming weight. At zero replacement the two lists have identical weights in each component, even when the matching is inaccessible.

**Role** Identify a collective observable. **Connection** Superpositions between different common weights can still carry the single-pair coherence of M01.

**Requires** M01, M02. **Sources** [Shared count](../science/model.md#why-the-shared-count-matters) · [Watrous §7.1][book]

### M05 Why can both lists be averaged independently?

**Target** A simultaneous relabeling fixes the tensor power of identical pairs. After a uniform shuffle the relative permutation stays uniform under any separate relabelings.

**Role** Establish the symmetry of the density operator. **Connection** Invariance under conjugation allows several spin sectors to coexist.

**Requires** M04. **Sources** [Permutation averages](../science/model.md#local-spin-flags) · [Watrous §7.1][book]

### M06 Which registers does the permutation average erase?

**Target** A local spin sector contains a ladder of magnetizations and a multiplicity space. Averaging removes cross-sector entries and makes each multiplicity register maximally mixed.

**Role** Reduce the state to spin blocks. **Connection** The number of copies of each ladder still contributes to the probability of its sector.

**Requires** M05. **Sources** [Spin decomposition](../science/model.md#local-spin-flags) · [Watrous §7.1][book]

### M07 Which local measurement preserves the useful coherence?

**Target** The parties can exchange their spin labels and discard the mixed multiplicities reversibly. Reading the exact level would destroy transitions between weights.

**Role** Specify the available classical information. **Connection** A spin label selects a whole ladder on which a later local operation can act coherently.

**Requires** M04, M06. **Sources** [Accessible labels](../science/model.md#local-spin-flags) · [Watrous §7.1][book]

### M08 What is one copy in the distillation problem?

**Target** One copy is an entire freshly shuffled batch. For fixed batch size, the rate counts output Bell pairs per attempted batch as the number of independent batches grows.

**Role** Fix the unit of the claim. **Connection** Shared labels let the parties sort many copies by outcome frequencies, with failed attempts included.

**Requires** M07. **Sources** [Operational model](../science/model.md) · [Watrous §6.2.2][book]

### M09 When do hashing and a separable comparison give the same rate?

**Target** For matched levels, Bob's marginal has the same entropy as the joint diagonal. Hashing achieves the entropy gain under dephasing. Relative entropy against that separable diagonal bounds the rate from above.

**Role** Give an exact finite-size benchmark at zero replacement. **Connection** The classical flag entropies cancel when the block contributions are averaged.

**Requires** M07, M08. **Sources** [Fixed-size identity](../science/entropy.md#exact-rate-at-fixed-size) · [Watrous §6.2.2][book]

### M10 What can a partial transpose tell us about a rate?

**Target** Logarithmic negativity bounds two-way distillation from above. For a direct sum of subnormalized blocks the trace norms add before taking the logarithm.

**Role** Supply a converse when matched support fails. **Connection** A positive upper bound still leaves the construction of an attainable protocol open.

**Requires** M03, M06, M08. **Sources** [Critical theorem](../science/critical.md) · [Watrous Definition 6.39][book]

## Innovation

### M11 How can a single matrix entry represent an entire permutation class?

**Target** Count upward changes, downward changes and common ones. Normalizing the sum over equal counts gives a unit Hilbert–Schmidt norm and a fixed shift $`d=a-b`$.

**Role** Replace labeled strings by a small set of indices. **Connection** The total number of changes controls attenuation, while their difference controls the ladder transition.

**Requires** M02, M05. **Sources** [Weight-shift expansion](../science/model.md#an-exact-expansion-in-weight-shifts) · [Watrous §7.1][book]

### M12 What is the amplitude of this shift on one spin ladder?

**Target** The singlet factors contribute a determinant. Counting flips on the remaining symmetric sites and normalizing both weights gives the finite coefficient. Distinct degrees are orthogonal after multiplicity weighting.

**Role** Make the compression exact. **Connection** This orthogonality later controls the entropy error from high degrees.

**Requires** M06, M11. **Sources** [Finite coefficient and identity (1)](../science/basis.md#the-coefficient-at-finite-size) · [Watrous §7.1][book]

### M13 Why can distant transitions be discarded even after transposition?

**Target** Detailed balance turns the count transition into a symmetric contraction. A rank bound on each normalized shift then controls the degree tail. Bounded expected replacements also control large count displacements.

**Role** Keep the error independent of matrix dimension. **Connection** A local weighted shift has trace norm equal to the sum of its absolute entries, which survives transposition.

**Requires** M02, M10, M11. **Sources** [Trace-norm estimates](../science/model.md#tail-bounds-that-survive-transposition) · [Watrous Definition 6.39][book]

### M14 What does a bounded shift look like on a growing spin ladder?

**Target** Counting sites first lowered and then restored gives a triangular identity. Its inverse yields a radial polynomial times a possible square root in the coordinate $`x=2(j^2-m^2)/n`$.

**Role** Find the limiting local amplitudes. **Connection** Bounded changes of the starting level leave this coordinate asymptotically unchanged on compact spin ranges.

**Requires** M12. **Sources** [Compact coefficient limit](../science/basis.md#compact-convergence-on-a-ladder) · [Watrous §7.1][book]

### M15 What law weights the ladder entries before coherence is restored?

**Target** At complete dephasing and zero replacement, the common count is binomial and the two spins are conditionally independent. The two squared radii approach independent unit exponentials, independent of the scaled normal count.

**Role** Define the reference measure. **Connection** Its continuity at zero radius makes fixed strips at ladder ends negligible.

**Requires** M04, M06, M14. **Sources** [Reference measure](../science/basis.md#reference-measure-and-ladder-endpoints) · [Watrous §7.1][book]

### M16 Why does a relative angle enter the calculation?

**Target** Attaching the Fourier phase of each weight shift turns the radial factors into complex Hermite polynomials. The weighted sum is a correlated Gaussian likelihood ratio in squared mean.

**Role** Combine all fixed degrees into one limiting function. **Connection** Its angular mean changes the radial measure, and its other Fourier coefficients retain the coherences.

**Requires** M14, M15. **Sources** [Gaussian expansion](../science/basis.md#angular-expansion-and-control-of-all-degrees) · [Watrous §7.1][book]

### M17 How can rare spin outcomes be removed from an entropy calculation?

**Target** Multiplicity-weighted orthogonality bounds a second moment relative to the diagonal reference. An outcome set of small mass then has uniformly small entropy contribution even as the ladders grow.

**Role** Justify the spin and degree cutoffs in the exact rate. **Connection** Entropy weights small eigenvalues differently from the trace norm used in M13.

**Requires** M09, M12, M15. **Sources** [Second moment and rare spins](../science/entropy.md#a-dimension-independent-second-moment) · [Watrous §6.2.2][book]

### M18 How does the zero-replacement rate become angular information?

**Target** Closed walks on a finite band select the constant Fourier coefficient of each matrix power. Polynomial approximation and the second moment pass this identity to entropy, leaving mean relative entropy of the conditional angle from uniformity.

**Role** Establish the positive finite limit $`C(q)`$. **Connection** Subtracting the radial mutual information from the full Gaussian mutual information isolates precisely this angular contribution.

**Requires** M09, M16, M17. **Sources** [Trace limit](../science/entropy.md#trace-limit-at-fixed-degree) and [angular rate](../science/entropy.md#removing-the-cutoffs-and-evaluating-the-limit) · [Watrous §6.2.2][book]

### M19 How robust is this value to a vanishing expected number of replacements?

**Target** Conditional on a hidden count of $`t`$ replacements, the weight difference has at most $`2t+1`$ values. The cost of mixing the conditional states is bounded by the entropy of the count.

**Role** Extend the exact endpoint to $`np_n\to0`$. **Connection** Both penalties vanish with the mean, even though the parties never observe the count.

**Requires** M02, M08, M18. **Sources** [Vanishing mean](../science/rates.md#vanishing-expected-replacements) · [Watrous §6.2.2][book]

### M20 What changes when the expected number of replacements approaches a positive constant?

**Target** Near the central weights, gains and losses converge to independent Poisson counts of mean $`\lambda/4`$ each. Their difference has probabilities $`e^{-B}I_t(B)`$ with $`B=\lambda/2`$.

**Role** Find the displacement law at fixed mean. **Connection** It multiplies the angular Fourier coefficient of a coherent shift, keeping mismatch and coherence distinct.

**Requires** M02, M13, M16. **Sources** [Count transition](../science/critical.md#first-resolve-changes-of-count) · [Watrous §7.1][book]

### M21 How do the two transpose lattices enter the norm?

**Target** Bob's transpose conserves total weight. Centering Alice's weight at half that total yields integer or half-odd coordinates according to parity. Count each shift and displacement once across the two lattices.

**Role** Justify summing the block norms. **Connection** Bounded shifts give bounded block sizes, and the integrated tail estimate controls the error as the cutoff grows.

**Requires** M03, M13, M15, M20. **Sources** [Transpose coordinates and summation](../science/critical.md#two-ladders-for-the-transpose) · [Watrous Definition 6.39][book]

### M22 Where does the limiting partial transpose acquire negative eigenvalues?

**Target** For angular concentration $`A\le B`$ the kernel is positive. For $`A\gt B`$, column reflection swaps the parameters without changing singular values and gives norm above one.

**Role** Identify which outcomes a filter might keep. **Connection** As the fixed mean grows, the mass contributing excess norm goes to zero by integrable domination.

**Requires** M16, M21. **Sources** [Reflection calculation](../science/critical.md#diagonalizing-the-sign-by-reflection) · [Watrous Definition 6.39][book]

### M23 How can adjacent levels isolate this region?

**Target** Assign amplitude $`1/\sqrt2`$ to each two-level interval and complete the instrument by failure. Pool matching intervals. Use monotonicity of $`I_1/I_0`$ to find a window inside $`A\gt B`$ with Bell fidelity above one half.

**Role** Recover two qubits while preserving a coherent transition. **Connection** The window has positive mass for each fixed finite mean, even when it is far into the radial tail.

**Requires** M07, M16, M20, M22. **Sources** [Local filter](../science/recovery.md#keep-two-adjacent-levels) and [fidelity](../science/recovery.md#what-survives-pooling) · [Watrous §6.2.2][book]

### M24 How does a probabilistic success give an unconditional rate?

**Target** A fixed fidelity advantage permits finitely many recurrence rounds followed by hashing. Charging discarded pairs and imposing quotas just below the success frequencies gives a positive yield per attempted batch.

**Role** Supply the lower bound at each finite mean. **Connection** The many-batch limit makes the probability of failing a quota vanish even for a rare acceptance window.

**Requires** M08, M23. **Sources** [Recurrence and quotas](../science/recovery.md#from-successful-qubits-to-a-rate) · [Watrous §6.2.2][book]

### M25 Which replacement sequences force extinction?

**Target** Bob can add replacements locally. Compare with each fixed mean to show extinction for every diverging sequence and a positive lower limit for every bounded sequence. Apply both arguments to subsequences of oscillating means.

**Role** Establish the two threshold equivalences. **Connection** A diverging subsequence alone can force the lower limit to zero while other subsequences retain a useful rate.

**Requires** M10, M22, M24. **Sources** [Diverging counts](../science/critical.md#consequence-for-diverging-noise-counts) and [oscillations](../science/recovery.md#the-threshold-including-oscillating-sequences) · [Watrous §6.2.2][book]

### M26 Why do the upper and lower bounds have the same large-mean exponent?

**Target** Price the radial tail beyond $`B`$ and a fixed-width interval just beyond it. Show that recurrence costs only a polynomial factor in the mean. Recover the natural-log slope $`-(1/q-1)/2`$ for both envelopes.

**Role** Separate the known exponent from the open optimal rate at fixed positive mean. **Connection** The size limit comes first at each fixed mean. This slope alone gives no uniform exponent for all diverging sequences.

**Requires** M19, M22, M23, M24, M25. **Sources** [Large-mean estimates](../science/rates.md#many-replacements-after-the-large-batch-limit) · [Watrous §6.2.2][book]

### M27 Why can clean zeros change the conclusion at fixed replacement probability?

**Target** Set $`q=3/4`$ and $`p_n=1/5`$. Move a unitary acting on all Bell halves to the reference by transposition. Then replace some travelling halves by clean zeros and compute how the travelling rank changes.

**Role** Identify the new preparation resource. **Connection** The reduced rank lets the sender repeat a chosen pair of levels in distinct multiplicity spaces of a spin proportional to batch size.

**Requires** M06, M08, M25. **Sources** [Polarized input](../science/polarized.md) · [Spin counting](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/d3513cf99bd541751ed1243ccc8e061615f060c9/science/unflagged.md) · [Watrous §§6.3.1, 7.1][book]

### M28 How should Bob combine his output spins?

**Target** Start with input spin $`j\sim sn/2`$ and the two highest levels along x. Use rotation orthogonality to recover the projected state for each output spin. Sum the unnormalized matrices and check that their combined trace is the success probability.

**Role** Obtain a physical two-qubit state with all failures charged. **Connection** The output spin concentrates near $`3j/5`$ on the scale $`\sqrt n`$. Equal weights for different spins would give the wrong experiment.

**Requires** M07, M12, M27. **Sources** [Projection and spin probabilities](../science/polarized.md) · [Watrous §7.1][book]

### M29 Why does a negative minor appear before raw Bell fidelity exceeds one half?

**Target** Check the scaled minors $`171/3424`$ at $`s=2/5`$ and $`-153/2744`$ at $`s=1/2`$. At $`s=0.445`$, equalize the two mismatch populations. Verify that the fidelity crosses one half and that success remains positive.

Also test a finite $`s=2/5`$ batch with a positive pooled minor and useful individual output spins. Compare the [bound retaining all spins](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/d3513cf99bd541751ed1243ccc8e061615f060c9/science/rotation-bound.md) and the clean cost at $`4/9`$.

**Role** Convert the sign change at $`4/9`$ into an attainable rate above it. **Connection** The filter replaces the arithmetic mean of the mismatch populations in the fidelity test by their geometric mean.

**Requires** M03, M24, M28. **Sources** [Balancing and recurrence](../science/polarized.md) · [Watrous §6.2.2][book]

### M30 When can the laboratories profit from keeping slot labels?

**Target** With a 20% clean budget, show that reshuffling recovers the full-shuffle protocol at 45% pinned. For five pins among ten slots, derive the correct arrival probability 0.6. Then check the limiting probe example at 49% pinned. Balance the two mismatch populations and use a sum of error probabilities to justify recovering all probe lists jointly.

**Role** Separate a constant number of ebits per batch from a linear yield. **Connection** Signal probes share one hidden permutation. Independence across batches at fixed size suffices for distillation. The full converse includes equality at the routing boundary. In the separate unencoded model, explain why [an occasional exact address](../science/addresses.md) beats a bin and why the mixed companions in the proof cannot be read as flags.

**Requires** M03, M05, M08, M24, M27, M29. **Sources** [Address example](README.md#eight-possible-places-for-one-partner) · [Hidden pins and two protocols](../science/routing.md) · [Collective bound](../science/routing.md#why-the-boundary-includes-equality) · [Watrous §§6.2.2, 7.1][book]

[book]: https://cs.uwaterloo.ca/~watrous/TQI/
