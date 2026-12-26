# What was known about forgotten pairing?

## Identical pure links and counting measurements

[Eisert, Felbinger, Papadopoulos, Plenio and Wilkens](https://arxiv.org/pdf/quant-ph/9907021) considered exactly the physical loss of ordering on one side. For an even number of Bell pairs their equations (17)–(19) give the average logarithm of the spin dimension. They also treat identical partially entangled pure links. [Bartlett and Wiseman](https://arxiv.org/pdf/quant-ph/0303140) and [Jones et al.](https://arxiv.org/pdf/quant-ph/0608056) analyze entanglement under symmetry restrictions, including the permutation example. This is the source of the logarithmic pure-pair benchmark.

The relevant distinction is between mixing caused by lost labels alone and a mixed **individual** link before the loss. Phase flips leave the two weights equal but spread the two spin flags apart. Applying the pure formula to each privately sampled error pattern would give the laboratories an unavailable flag. The [angle contribution](../science/entropy.md) quantifies what can actually be extracted without it.

[Bancal et al.](https://arxiv.org/pdf/0810.0942), especially Section IV, compare the pure-link entanglement benchmark with coherently indistinguishable particles and investigate the noise tolerance of particular Bell tests. A measured histogram discards quantum coherences that the present protocol can keep.

## Which ingredients are inherited?

* [Watrous](https://cs.uwaterloo.ca/~watrous/TQI/) develops the operational definition of distillable entanglement, the partial transpose test and permutation-invariant operators. We use the usual qubit spin decomposition. The [learning bridge](../learning/README.md) explains the additional steps.
* [Rains, Theorem 6.2](https://arxiv.org/pdf/quant-ph/0008047) gives the PPT distillation formula for maximally correlated states. [Devetak and Winter, Theorem 10](https://arxiv.org/pdf/quant-ph/0306078) give the one-way hashing inequality. We show why the latter plus a separable comparison suffice for the flagged blocks at zero replacement. The entropy evaluation in growing dimension requires an additional estimate.
* [Vidal and Werner, Proposition 7](https://arxiv.org/pdf/quant-ph/0102117) bound distillable entanglement by logarithmic negativity. Our calculation evaluates the bound by retaining both total-weight parities. It does not assert equality with distillable entanglement at positive replacement mean.
* [Bennett et al., Sections 3.2.1 and 3.2.3](https://arxiv.org/pdf/quant-ph/9604024) develop the recurrence and hashing methods. The task here is to extract qubits that meet the fidelity condition with nonvanishing probability after shuffling. The measured spin and interval labels are generated locally.
* [NIST DLMF §10.40](https://dlmf.nist.gov/10.40) supplies the large-argument Bessel expansions. The complex Hermite expansion, radial normalization, limiting operator and control of the tails are derived in the [scientific account](../science/README.md).

## Encoding with clean travellers

The [polarized input extension](../science/polarized.md) combines the clean-register constraint of [Shuffled Qubit Purity Threshold](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/9159b151eb9c1ce1e393cee51d15884a14e6fd99/science/channel.md) with the unflagged noise studied here. The [companion proof](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/d3513cf99bd541751ed1243ccc8e061615f060c9/science/unflagged.md) bounds partial transpose norms uniformly over all input spins, including states entangled with a reference. The recovery calculation here uses the two highest spin levels, resolves the probabilities of Bob's output spins by rotation-group inversion and balances the two unequal error populations before recurrence.

[Ahmed et al., Theorem 1](https://arxiv.org/pdf/2612.35474) analyze the Gaussian limit for a symmetric input. The encoded spin here can occupy a smaller irreducible representation with exponentially many copies. Its multiplicity pays for the occupied rank, and the other sites contribute noise even when represented by singlets. The calculation derives the required low-level limit directly.

## Nearby models for unencoded pairs

[Entanglement Matching Metadata](https://github.com/GoGoKo699/Entanglement-Matching-Metadata/blob/8a6a9f7236902dcf9b8150da342ef7ae09b62140/science/achievability.md) adds limited advice to ideal links. [Quantum Permutation Noise Limits](https://github.com/GoGoKo699/Quantum-Permutation-Noise-Limits/blob/1ae12780408c9b120a90a6dd55b1ea1fe74d62cd/science/replacement_noise.md) permits optimized encodings. Its replacement ceiling can remain positive as size grows. [Shuffled Qubit Purity Threshold](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/9159b151eb9c1ce1e393cee51d15884a14e6fd99/science/channel.md) studies clean slots and fixed particle loss. Its [two-level extraction and recurrence bound](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/9159b151eb9c1ce1e393cee51d15884a14e6fd99/science/filter.md) share the idea of retaining a qubit in each spin space. Here all wires arrive, phase noise selects an axis, and the useful intervals depend on the transverse radii. The new test compares two Bessel ratios.

[Quantum Learning Correspondence, Theorem 7](https://github.com/GoGoKo699/Quantum-Learning-Correspondence/blob/7eb52dd15b7209635d8f7ba579b1e7f51699b2bb/science/separate-list-readout.md) gives a classical Gaussian description for uniform marginals with a fixed strict contraction gap. The correlation singular values of the present source before replacement are $`1,q,q`$. Replacement multiplies them by $`1-p_n`$. In the critical window the largest one approaches unity. The uniform hypothesis fails, and a bounded decision score would in any case require a separate argument to control many-batch distillation. Resolving a discrete count displacement alongside the transverse Gaussian variables is essential.

[Histogram Bell Nonlocality](https://github.com/GoGoKo699/Histogram-Bell-Nonlocality/blob/1ac6b9d042626170875ba58749df997a0e0001fc/science/replacements.md) also encounters an expected replacement count. Its particular classical-output Bell distance can vanish at a finite mean. The quantum yield here stays positive at every fixed finite mean. These are different operational tests.

The Gaussian channels of [Ahmed et al.](https://arxiv.org/abs/2609.39747) and [the general qubit-channel analysis](https://arxiv.org/abs/2612.35474) concern encodings into the symmetric input space. For the unencoded source our travelling marginal is maximally mixed on the entire register. The fully symmetric sector alone has probability $`(n+1)/2^n`$. A code on that sector would miss typical inputs.

This comparison concerns the cited models and results. The distinctions do not establish an exhaustive priority claim.

[Structured bibliography](references.bib) · [Scientific account](../science/README.md)

## Repeated batches with hidden pins

The [two protocols](../science/routing.md) use the same per-batch accounting as the fully shuffled problem. [Shuffled Qubit Purity Threshold](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/d3759c2d5345c623b812692a3e9c602ce8ed8d14/science/routing.md) bounds the polarization with the reference intact. [Partial Shuffle Entanglement](https://github.com/GoGoKo699/Partial-Shuffle-Entanglement/blob/fd8e32edc023a8e1f7290898e2054347d6e13f60/science/routing.md) proves the upper bound under a fresh uniform hidden set and a hard clean-slot budget. Its earlier one-block guarantee under a minimum number of correct positions uses a different source model and success criterion.

## Separate noisy matching messages

The ideal matching law cited above allows joint helper coding. The [separate-alphabet result](https://github.com/GoGoKo699/Entanglement-Matching-Metadata/blob/efb6857400ba59ce5a5223ba919915b17e5c8508/science/noisy.md) in Entanglement Matching Metadata bounds an arbitrary stochastic label on a fresh noisy batch. It uses our [exponential transpose estimate](../science/addresses.md). The singlet representative comes from [the spin calculation](../science/basis.md). The use of replacement events to make mixed companions, the reserve comparison for bins and the constant-string lower bound concern the unencoded source at fixed noise. The recovery step uses the Bennett et al. recurrence and hashing protocols cited above.
