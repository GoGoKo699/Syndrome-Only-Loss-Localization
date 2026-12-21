# Related work and scope of the contribution

The project studies a particular inference problem: a fixed, unflagged set of missing data qubits is already present in a CSS stabilizer memory before probing starts. A requested measurement of an original generator instead measures its restriction to the surviving data. Measurements may be selectively interleaved; independent classical flips affect their reported outcomes. The objective is exact localization without learning a logical observable, rather than estimating the logical error rate of a complete circuit-level error-correction experiment. See [the model](../science/model.md), [the identifiability result](../science/invariant.md), [surface-code reconstruction](../science/geometry.md) and [depth bounds](../science/depth.md) for the precise assumptions and results.

## Loss inference and the closest antecedent

**S. Nishio, T. Uno, F. Kobayashi, T. Satoh and D. E. Browne**, [*Qubit Loss Inference with Stabilizer Codes without Leakage Detection Units*](https://arxiv.org/abs/2607.29603v2), arXiv:2607.29603v2 (2026). See especially [Sections III–V and Appendix B](https://arxiv.org/html/2607.29603v2).

This is the closest antecedent. Their commutation-parity relation for stabilizers restricted by loss, and the accompanying fluctuating-check mechanism, are inherited here. They identify checks with randomized outcomes, express the inference using a random-check set and examine maximum-likelihood and greedy set-cover inference. That vertex-set description records which check is incident to an odd anticommutation; it does not specify every anticommuting pair. Even idealized identification from this compressed summary need not be unique.

The present problem instead asks what can be recovered when we can choose short measurement sequences and learn the **pairwise** commutator bits, not merely the set of fluctuating checks. Our proofs establish that the full loss-induced commutator signature is a complete *transcript* invariant on the family of individually correctable CSS loss masks, meaning that exact mask inference is possible precisely when the signature is injective on the promised family. The toric and planar constructions exploit geometry rather than invoking a general-purpose combinatorial search over masks. The toric construction gives order-matched minimax parallel measurement-depth bounds for the stated independent readout model and local check operations. The parity relation and the existence of loss-induced randomness are not claimed as new.

A collision of the random-check vertex summaries is not necessarily a collision of *full time-resolved histories* obtained by an arbitrary fixed extraction schedule. Such histories can retain temporal correlations beyond this vertex summary. No separation against all passive histories, or all algorithms using such histories, follows from the collision example in [geometry](../science/geometry.md).

## Physical and circuit-level context

**D. Bluvstein et al.**, [*A fault-tolerant neutral-atom architecture for universal quantum computation*](https://doi.org/10.1038/s41586-025-09848-5), Nature **649**, 39–46 (2026), first published online November 2025; [preprint under its earlier title](https://arxiv.org/abs/2506.20661).

The surface-code experiment reports that missing atoms can effectively switch off gates; the altered check operators can anticommute and produce sustained fluctuations. In particular, the sections on effects of loss during repeated QEC and on erasure information and superchecks provide direct physical context for the mechanism. Their decoder uses available erasure information, including information obtained at the final round. The present idealized identification protocol neither assumes these erasure flags nor models all aspects of that experiment. Our depth results concern the number of surviving-data check measurements in a specified local parallel model, not demonstrated experimental clock cycles or achievable logical performance.

**Y. Wang, X. Nie, J. Dai, Z. Ni, T. Zhang, H. Zhai and L. Chen**, [*AI-Enabled Qubit Loss Detection and Replenishment Strategy for Atom Array Quantum Computing*](https://arxiv.org/abs/2604.14269v3), arXiv:2604.14269v3 (2026); see the [full text](https://arxiv.org/html/2604.14269v3), Fig. 1, Sections II–III.

This work infers loss locations and Pauli corrections from syndrome histories using a spatiotemporal graph-neural-network decoder, and proposes replenishment from those predictions. It uses a fixed, hook-aware extraction schedule. The distinction here is the controlled choice of check measurements with state-independent inference guarantees, a CSS identifiability theorem, and a finite-noise parallel depth characterization for a fixed mask. This is not an empirical decoder benchmark, and the theorem does not compare accuracy under the paper's circuit-level noise or address replenishment.

**Y. Wang and T. A. Brun**, [*Adaptive Loss-tolerant Syndrome Measurements*](https://arxiv.org/abs/2603.17988v1), arXiv:2603.17988v1 (2026).

Their adaptive Shor-style extraction changes the measurement once erasure information and replacement are available. This can simplify recovery from correctable erasures. Here the erasure locations themselves are initially unknown, and selective check sequences are used to infer them. It is a different use of measurement control.

**B. M. Varbanov et al.**, [*Leakage detection for a transmon-based surface code*](https://arxiv.org/abs/2002.07119v1), npj Quantum Information **6**, 102 (2020), [doi:10.1038/s41534-020-00330-w](https://doi.org/10.1038/s41534-020-00330-w).

This work exploits stabilizer readout signatures and hidden-Markov models to infer leakage, including information from neighboring checks and analog ancilla readout. It gives a physical precedent for inferring defects from syndromes. A transmon leaking to a higher energy level need not behave as a permanently missing two-level system, and leakage detection/postselection is not the exact fixed-mask localization problem addressed here.

## Standard mathematical ingredients and educational source

- E. Knill and R. Laflamme, [*Theory of quantum error-correcting codes*](https://doi.org/10.1103/PhysRevA.55.900), Phys. Rev. A **55**, 900–911 (1997). The correction criterion specialized to support on a known erased subsystem is used in the invariant proof.
- S. Bravyi and B. Terhal, [*A no-go theorem for a two-dimensional self-correcting quantum memory based on stabilizer codes*](https://arxiv.org/abs/0810.1983v2), New J. Phys. **11**, 043029 (2009). Stabilizer cleaning is standard; the invariant proof supplies the required linear-algebra argument explicitly.
- A. Yu. Kitaev, [*Fault-tolerant quantum computation by anyons*](https://arxiv.org/abs/quant-ph/9707021), Ann. Phys. **303**, 2–30 (2003). The toric-code cell-complex and homological viewpoint are standard.
- B. M. Terhal, [*Quantum Error Correction for Quantum Memories*](https://arxiv.org/abs/1302.3428v7), Rev. Mod. Phys. **87**, 307–346 (2015). Sections II and III provide the stabilizer, erasure, subsystem-code and surface-code background used in the [educational route](../learning/README.md). The project-specific identifiability, reconstruction and depth results are not results of that review.

## What the results do and do not establish

The distinct mathematical combination studied here is controlled pairwise commutation interrogation of a punctured stabilizer algebra, identifiability of correctable CSS loss masks, constructive surface-code inversion, and parallel measurement-depth bounds. For the exact form and parameter range of each result, refer to the science pages; the toric depth theorem has specific size, sparsity, confidence and readout-noise restrictions. In particular, it does not establish a fault-tolerant circuit schedule with adversarial gate faults, a lifetime threshold for continuously changing loss, or a lower bound against unrestricted global observables. The sources above establish close precedents for the physical mechanism and for syndrome-based inference. They support a scoped technical distinction, not a claim of exhaustive literature coverage or guaranteed priority.

Bibliographic entries: [references.bib](references.bib).
