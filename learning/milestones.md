# Thirty milestones

The map has 14 background milestones and 16 innovation milestones. The background connects quantum measurement, stabilizer-code structure, erasure recovery, local geometry and statistical testing. The innovation phase uses those foundations to establish the measurement-order experiment, the complete information invariant, graph reconstruction and the optimal layer count. Both phases end by joining their pieces into one account.

Source-section numbers refer to the [Terhal educational anchor](anchor.md). All precise project-specific claims and assumptions are authoritative in the linked scientific pages. The map identifies what a reader should understand, rather than prescribing an assessment or a complete list of proof lemmas.

## Background and preliminaries

### M01 — Pauli operators on data qubits

- **Central question:** What do the operators X, Z and I actually do to a qubit, and how can their tensor products refer to several data sites at once?
- **Understanding target:** Distinguish the support and weight of a Pauli string from the dimension of the full data block.
- **Dependencies and story role:** None; introduces the local objects that form the checks.
- **Conceptual connection:** Missing sites will remove tensor factors from an otherwise known string.
- **Sources:** Anchor II.A, II.B; [model](../science/model.md).

### M02 — When Pauli strings commute

- **Central question:** How can two local operator conflicts cancel when we combine several sites?
- **Understanding target:** Compute the global commutation sign by counting local anticommutations modulo two, including the example of a two-site X string and Z string.
- **Dependencies and story role:** M01; moves from a local operator relation to a relation between whole strings.
- **Conceptual connection:** The original checks commute, but deleting one shared X/Z factor changes the parity.
- **Sources:** Anchor II.B and III.A.1; [model](../science/model.md).

### M03 — Projecting and reading a check

- **Central question:** What does ideal measurement of a Pauli string record, and how does it change the state?
- **Understanding target:** Explain the two projectors of a Hermitian involution, their probabilities and conditional state update; distinguish the sign report from the physical projection.
- **Dependencies and story role:** M01–M02; links operator algebra to an explicit experiment.
- **Conceptual connection:** These rules, not an independent fresh sample of the encoded state, govern every allowed sequential probe.
- **Sources:** Anchor II.A, II.A.1 and III.D.1; [model](../science/model.md).

### M04 — The stabilized code space

- **Central question:** Why can overlapping constraints protect more quantum information than a single measured observable?
- **Understanding target:** Describe the simultaneous +1 eigenspace of a commuting stabilizer group; distinguish a listed check from an independent generator, including legitimate redundancy.
- **Dependencies and story role:** M01–M03; builds the global code from local check measurements.
- **Conceptual connection:** The list the apparatus measures includes redundant checks that may become informative after loss.
- **Sources:** Anchor II.A and II.B; [model](../science/model.md).

### M05 — Ordinary error syndromes

- **Central question:** Why do standard stabilizer syndromes diagnose some errors without exposing the encoded state?
- **Understanding target:** Relate the syndrome of a Pauli error on present qubits to the signs of its commutators with the intact checks; distinguish errors that have the same syndrome.
- **Dependencies and story role:** M02–M04; establishes what conventional syndrome information describes.
- **Conceptual connection:** The project changes check operators by loss rather than merely changing the error on present carriers.
- **Sources:** Anchor II.A, II.B.1; [model](../science/model.md).

### M06 — Pure-X and pure-Z CSS structure

- **Central question:** What is gained by a check list whose operators each involve only X factors or only Z factors?
- **Understanding target:** Encode supports as binary vectors, identify the orthogonality required for all intact checks to commute and recognize that pure-X and pure-Z signs must be specified.
- **Dependencies and story role:** M01–M05; introduces a structured code family rather than arbitrary Pauli observables.
- **Conceptual connection:** Positive CSS generators allow separate reasoning about the pure-X and pure-Z words in the invariant proof.
- **Sources:** Anchor II.B.2; [model](../science/model.md), [invariant](../science/invariant.md).

### M07 — Logical operators and degeneracy

- **Central question:** How can operators commute with every stabilizer but still change the logical state?
- **Understanding target:** Distinguish a stabilizer, a Pauli operator in the normalizer, and a nontrivial logical Pauli; explain why multiplying by a stabilizer leaves the logical action unchanged.
- **Dependencies and story role:** M02, M04–M06; moves from error syndromes to the protected logical degrees of freedom.
- **Conceptual connection:** A lost subset is uncorrectable if it supports a nontrivial logical Pauli.
- **Sources:** Anchor II.A, II.B and II.B.1; [invariant](../science/invariant.md).

### M08 — Correctable erasures

- **Central question:** When can an unknown quantum state be recovered even though some physical qubits are completely gone?
- **Understanding target:** Explain the difference between a known erased subset and an unknown error position; use the absence of a supported nontrivial logical Pauli as the stabilizer criterion for a correctable subset.
- **Dependencies and story role:** M05, M07; introduces the correctability promise separately from learning the location.
- **Conceptual connection:** Correctability is a promise on the true mask, not a location oracle for the protocol.
- **Sources:** Anchor II.A (erasure discussion) and II.D; [invariant](../science/invariant.md).

### M09 — Logical and gauge degrees of freedom

- **Central question:** How can a measurement change physical information while leaving logical information, including reference correlations, untouched?
- **Understanding target:** Use the separation between logical and gauge algebras to express what preservation of all logical operators means; understand how logical representatives can be chosen to avoid a correctable erased subset.
- **Dependencies and story role:** M07–M08; connects code algebra to subsystem preservation.
- **Conceptual connection:** Punctured probes can act noncommutatively on gauge information while commuting with all cleaned logical Pauli operators.
- **Sources:** Anchor II.C–II.D; application of logical cleaning in [invariant](../science/invariant.md).

### M10 — Local stars and plaquettes

- **Central question:** Why do vertex and face checks on a square lattice commute?
- **Understanding target:** Locate data qubits on edges of the toric lattice and identify the support of a star and a neighboring plaquette; verify their two-qubit overlap in the intact code.
- **Dependencies and story role:** M02, M06–M07; grounds the abstract CSS structure in a spatial code.
- **Conceptual connection:** Every such corner overlap gives a potential equation relating two neighboring loss bits.
- **Sources:** Anchor III.A; [geometry](../science/geometry.md).

### M11 — Boundaries and global topology

- **Central question:** What changes when periodic boundaries are replaced by the boundaries of a planar patch?
- **Understanding target:** Distinguish the two toric logical cycles, planar boundaries and the local adjacency of checks; recognize that boundary checks cannot be omitted from a loss-identifiability argument.
- **Dependencies and story role:** M07–M10; extends a local picture to the whole code geometry.
- **Conceptual connection:** Reconstruction needs overlap-graph connectivity and an independent global correctability or sparsity promise.
- **Sources:** Anchor III.A–III.A.1; [geometry](../science/geometry.md).

### M12 — Classical report errors

- **Central question:** How does an independent noisy record change the evidence from an otherwise perfect quantum measurement?
- **Understanding target:** Model each classical sign flip as a binary symmetric channel; distinguish an observed mismatch due to report noise from a fair quantum projection outcome.
- **Dependencies and story role:** M03, M05; equips the measurement model with one specific classical imperfection.
- **Conceptual connection:** Repeated-report majority votes reduce readout error only when the underlying projected eigenvalue has not changed.
- **Sources:** Anchor III.B and III.D.1; [depth](../science/depth.md).

### M13 — Statistical tests and information

- **Central question:** What limits the reliability of inferring a hidden bit or choosing among many possible sites?
- **Understanding target:** Explain conditional Bernoulli sampling, tail bounds, union bounds and KL divergence; distinguish joint exact recovery from estimating a marginal error rate.
- **Dependencies and story role:** M12; introduces the information tools for both the construction and converse.
- **Conceptual connection:** False negatives and false positives have different multiplicities and different rates near perfect readout.
- **Sources:** Local statistical derivations in [depth](../science/depth.md); the anchor supplies the noisy-syndrome setting (III.B), not the depth theorem.

### M14 — Synthesis: the measurement interface

- **Central question:** Exactly what experiment is allowed, what quantity is charged, and what output is demanded?
- **Understanding target:** State the positive CSS list, fixed physically absent loss mask, erasure-correctability promise, ideal punctured check projectors, optional independent classical report flips, permitted adaptive schedule, and measurement-layer budget.
- **Dependencies and story role:** M01–M13; integrates the quantum, geometric and statistical foundations into one operational problem.
- **Conceptual connection:** Distinguish mask localization from ordinary syndrome decoding, directly supplied flags, arbitrary new observables and circuit-level fault tolerance.
- **Sources:** [Project model](../science/model.md) and [scientific overview](../science/README.md); anchor II and III.

## Narrative and innovation

### M15 — A lost-overlap parity

- **Central question:** How does physical loss change the commutation relation between two previously commuting checks?
- **Understanding target:** Compute each punctured commutation bit as the binary overlap of the lost-site indicator with the known local conflict vector; explain why the original even parity becomes a measured lost parity.
- **Dependencies and story role:** M02, M06, M14; introduces the algebraic quantity that carries location information.
- **Conceptual connection:** This parity formula turns the missing-carrier problem into a known binary linear map.
- **Sources:** [Model](../science/model.md); anchor II.B, III.A.1.

### M16 — The A–B–A probe

- **Central question:** Can the relation between two unknown restricted operators be learned without measuring a new operator?
- **Understanding target:** Follow the three projective measurements and show why the first and final A signs always agree for commuting restrictions, whereas the final sign is fair after an anticommuting middle measurement.
- **Dependencies and story role:** M03, M15; constructs a direct operational readout of one pair bit.
- **Conceptual connection:** The order of ordinary checks exposes an operator-level signature, independent of the entering gauge state.
- **Sources:** [Model](../science/model.md), [worked bridge](bridge.md).

### M17 — Parallelization with ordinary meters

- **Central question:** How can many pair bits be investigated without executing one triple for every pair in sequence?
- **Understanding target:** Explain support-conflict coloring and the same-type schedule in which an X check has at most one selected neighboring Z check; distinguish actual measurement layers from gate subslots.
- **Dependencies and story role:** M10, M14–M16; upgrades the local probe to a code-wide procedure.
- **Conceptual connection:** Bounded locality makes the number of required color classes independent of the block size.
- **Sources:** [Model](../science/model.md), [depth](../science/depth.md); anchor III.A and III.D.1.

### M18 — Histories as products of projectors

- **Central question:** Why must a claim about all adaptive schedules consider complete histories, not only individual pair experiments?
- **Understanding target:** Expand the probability of a fixed measurement history into sums of ordered Pauli words, and identify the signs introduced by reordering them using the commutation matrix.
- **Dependencies and story role:** M03, M15–M16; begins the converse for all available information.
- **Conceptual connection:** It remains to determine canonical word expectations, not just their ordering.
- **Sources:** [Invariant](../science/invariant.md); anchor II.B–II.C.

### M19 — The radical and positive words

- **Central question:** Why are canonical word expectations fixed by the punctured commutation matrix for promised correctable CSS losses?
- **Understanding target:** Distinguish words outside the radical, whose expectations vanish by an anticommuting stabilizer, from radical words, whose expectations are one under the correctability and positive CSS hypotheses.
- **Dependencies and story role:** M06–M09, M18; supplies the key missing expectation rule.
- **Conceptual connection:** Careful handling of phases and discarded factors is what makes the matrix a complete invariant rather than just a useful statistic.
- **Sources:** [Invariant](../science/invariant.md).

### M20 — Equality of transcript laws

- **Central question:** What information cannot be recovered by any more elaborate scheduling of the same checks?
- **Understanding target:** Combine the history expansion and canonical expectations to prove that equal commutation matrices give equal laws for every allowed adaptive schedule, and contrast this with the A–B–A distinction when matrices differ.
- **Dependencies and story role:** M16, M18–M19; integrates the local probe with the converse.
- **Conceptual connection:** The matrix is exactly the information available through the stipulated interface, rather than a heuristic compression.
- **Sources:** [Invariant](../science/invariant.md).

### M21 — Logical preservation during localization

- **Central question:** Does learning the loss mask itself damage the protected state?
- **Understanding target:** Explain why every cleaned logical Pauli acts on the survivors and commutes with every punctured check; translate that algebraic fact into conditional preservation of the logical state and reference correlations.
- **Dependencies and story role:** M08–M09, M16, M20; turns a statistical diagnosis into a nondemolition logical operation.
- **Conceptual connection:** Correct-mask localization followed by a known-erasure recovery gives an all-trial logical guarantee; the measurement probes need not preserve the physical code space.
- **Sources:** [Invariant](../science/invariant.md), [model](../science/model.md); anchor II.C–II.D.

### M22 — Which masks can be identified?

- **Central question:** When does a binary signature determine the actual list of missing sites?
- **Understanding target:** Relate injectivity on the promised mask family to the kernel of the signature map, and explain the sparse criterion using differences of two masks; understand the Shor-code ambiguity as an obstruction for allowed measurements.
- **Dependencies and story role:** M08, M15, M20; converts the information invariant into an identifiability theorem.
- **Conceptual connection:** Distinct correctable masks can still be indistinguishable in a general CSS code.
- **Sources:** [Invariant](../science/invariant.md); anchor II.A and II.B.2.

### M23 — The overlap graph as a decoder

- **Central question:** How can a toric loss mask be reconstructed from pair parities rather than a general binary-system solution?
- **Understanding target:** Build the graph with data sites as vertices and two-site conflicts as edges; explain propagation of loss labels along a spanning tree and why connectivity leaves only a complement ambiguity.
- **Dependencies and story role:** M10, M15, M22; exploits the specific geometry to obtain a transparent constructive decoder.
- **Conceptual connection:** Local A–B–A statistics become global classical constraints without measuring additional quantum products.
- **Sources:** [Geometry](../science/geometry.md), [worked bridge](bridge.md); anchor III.A.1.

### M24 — Resolving the complement

- **Central question:** Which of the two masks reconstructed by the overlap graph is physically possible?
- **Understanding target:** Explain both the fewer-than-half sparsity rule and, for arbitrary correctable masks with nonzero logical dimension, the no-cloning argument excluding two correctable complementary masks.
- **Dependencies and story role:** M08, M23; inserts the operational promise exactly where geometry alone is insufficient.
- **Conceptual connection:** A graph algorithm and a code-correctability test perform distinct tasks; for the square torus both are linear-time classical algorithms by using primal and dual cycle-winding tests. Neither implies that all arbitrary loss masks are recoverable.
- **Sources:** [Geometry](../science/geometry.md); anchor II.A and III.A.

### M25 — Geometry at a planar boundary

- **Central question:** Does the same overlap strategy remain informative on a rotated planar surface-code patch?
- **Understanding target:** Trace the interior and boundary two-site overlaps, including the corner connections, and explain why connectivity rather than periodicity enables reconstruction.
- **Dependencies and story role:** M11, M23–M24; tests the graph mechanism beyond the toric example.
- **Conceptual connection:** Boundary conventions are part of the check list and must be kept when applying the geometric reconstruction.
- **Sources:** [Geometry](../science/geometry.md); anchor III.A.

### M26 — Why the pair signature matters

- **Central question:** What is gained over simply collecting the set of checks whose outcomes flicker?
- **Understanding target:** Compare a vertex summary of random checks with a pair-resolved commutation signature; read the explicit equal-summary but unequal-signature toric example and the scope of that comparison.
- **Dependencies and story role:** M20, M23; interprets the additional observable information rather than introducing another probe.
- **Conceptual connection:** Two distinct correctable masks may share the compressed check summary but remain distinguishable via the ordered pair experiment; this does not rule out every other full-history method.
- **Sources:** [Geometry](../science/geometry.md), [scientific overview](../science/README.md).

### M27 — Noiseless depth and sparse odds

- **Central question:** Why does reliable layer depth scale logarithmically with the loss budget instead of the full array size when reports are perfect?
- **Understanding target:** Bound the number of odd pair parities by bounded check incidence times the number of losses; combine repeated probes, conditional fair signs and a union bound to obtain the noiseless upper scaling.
- **Dependencies and story role:** M13, M16–M17, M23–M24; attaches an explicit resource guarantee to the construction.
- **Conceptual connection:** Zero false positives mean that the large set of commuting pairs incurs no multiple-testing penalty.
- **Sources:** [Depth](../science/depth.md).

### M28 — The crossover caused by noisy reports

- **Central question:** Why does noisy readout introduce a second term involving the full block size?
- **Understanding target:** Compare commuting and odd mismatch laws, see why low-noise threshold tests and high-noise in-place repetitions are appropriate in different ranges, and express the result using the symmetric bit-flip divergence.
- **Dependencies and story role:** M12–M13, M17, M27; extends the achievability result to the specified report-error model.
- **Conceptual connection:** The sparse odd-pair failure budget and the full-array false-flag budget are distinct resources, both charged to the measurement schedule.
- **Sources:** [Depth](../science/depth.md); anchor III.B for the distinction between report and quantum faults.

### M29 — Matching converses from separated loss sites

- **Central question:** Why can no allowed adaptive measurement order eliminate either depth cost?
- **Understanding target:** Recognize the separated correctable candidate-site family, its independent effective gauge bits, and the simulation of adaptive histories from a stronger classical observation interface. Explain the joint exact-recovery obstruction and the noisy many-location and binary-testing obstructions.
- **Dependencies and story role:** M13, M20, M22, M27–M28; turns the two constructive costs into unavoidable lower bounds.
- **Conceptual connection:** The matching depth law addresses every allowed schedule, not just the proposed three-layer protocol.
- **Sources:** [Depth](../science/depth.md).

### M30 — Synthesis: an optimal logical-safe localization protocol

- **Central question:** What does the complete result establish, and where does that guarantee end?
- **Understanding target:** Explain the flow from punctured commutation, through pair probes and complete invariant, to graph recovery, logical preservation and the matching noisy/noiseless layer-depth law. State the static known-code, correctable-loss and report-only assumptions and the distinct resource charges.
- **Dependencies and story role:** M14–M29; joins the theorem, protocol, converse and limitations into an operational whole.
- **Conceptual connection:** Measurement order reveals exact location information while preserving the logical system; dynamic loss, uncontrolled circuit noise, and a fault-tolerance threshold are separate questions.
- **Sources:** [Scientific overview](../science/README.md), [model](../science/model.md), [invariant](../science/invariant.md), [geometry](../science/geometry.md), [depth](../science/depth.md).

[Learning overview](README.md) · [Educational anchor](anchor.md) · [Source-to-project bridge](bridge.md)
