# Syndrome-Only Loss Localization

**How much time does a quantum memory need to find its missing data qubits using only its usual stabilizer-check meters?** This project identifies the complete information available from ordered CSS check measurements and gives a sharp localization-depth law for the square toric code.

A persistent loss removes tensor factors from the checks. Originally commuting checks can then anticommute: measuring one disturbs the sign of the other. Rather than summarize which individual checks fluctuate, measure a prescribed X-check, its Z-neighbor, and the X-check again on the same block. The resulting pair-specific disturbance reveals a binary parity of the lost sites. The commutation-parity criterion and fluctuating-check mechanism are [established ingredients](references/RELATED_WORK.md#loss-inference-and-the-closest-antecedent); the pair-resolved acquisition, completeness, geometry and resource bounds are the subject of this project.

| Result | What is established |
|---|---|
| Measurement information | For correctable loss masks, the punctured-check commutation matrix completely determines the transcript laws of all adaptive original positive pure CSS check measurements. |
| Exact localization | Connected parity graphs identify all sparse masks under the smaller-side promise on the square torus and the specified rotated planar patch. A correctability promise alone selects the unique correctable side. |
| Logical preservation | For a correctable true loss mask, the diagnostic measurements act only on the auxiliary surviving subsystem; the encoded state, including an untouched reference, is retained. |
| Measurement depth | Matching upper and adaptive lower bounds on the square torus, including a uniform crossover with classical report noise. |

For $`d\ge12`$ and $`n=2d^2`$ toric data qubits, known loss-count bound $`1\le t\lt n/2`$, target mask error $`0\lt\delta\le1/8`$ and known independent report noise $`0\le p\lt1/2`$, the optimal hard measurement-layer budget is

```math
T_{\mathrm{opt}}(n,t,p,\delta)
=\Theta\!\left(
 \ln\frac{t+1}{\delta}
 +\frac{\ln(n/\delta)}{D(p)}
\right),
\qquad
D(p)=(1-2p)\ln\frac{1-p}{p},
```

with $`D(0)=+\infty`$. The constants are uniform in the stated regime. A layer allows each original check to be read at most once. The construction uses the usual local check meters, deliberately ordered extraction, and classical parity decoding; it requires neither a loss flag nor a dedicated loss-detection unit. Its added measurement time is counted. The matching converse permits adaptive ordering in this same projective-check interface.

For perfect reports, locating one possible loss takes constant layer depth at fixed confidence, independent of lattice size. With any fixed positive report-error probability, the same task requires logarithmic depth. The theorem is not a circuit-level fault-tolerance threshold.

## Read the science

Start with the [question, model and exact claims](science/model.md). The scientific account develops the measurement-order experiment, proves what it can and cannot reveal, reconstructs loss masks, and compares its resource cost with all allowed adaptive protocols.

| To inspect | Read |
|---|---|
| Punctured-check model, pair-probe protocol, assumptions and result statements | [Model](science/model.md) |
| Complete invariant, correctable-mask collisions and exact preservation of logical information | [Measurement invariant](science/invariant.md) |
| Square toric and rotated planar parity graphs, sparsity and correctability promises, explicit ambiguity of vertex summaries | [Surface-code geometry](science/geometry.md) |
| Optimal layer depth, readout-noise crossover, adaptive information lower bounds and meter resources | [Depth theorem](science/depth.md) |
| Established ingredients, closest loss-inference work and distinct claims | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |
| Exact examples and finite checks | [Verification](verification/README.md) |

Use the [scientific index](science/README.md) for the connected proof route. The toric depth result is not asserted as a matching lower bound for the rotated planar patch. On either geometry, diagnosing an uncorrectable loss mask is distinct from recovering quantum information.

## Learn the project

The single educational anchor is **Barbara M. Terhal, _Quantum Error Correction for Quantum Memories_ (2015)**. The [anchor](learning/anchor.md) identifies the relevant sections of the review, and the [bridge](learning/bridge.md) connects them to the project's measurement, algebraic and statistical results.

The [30-milestone map](learning/milestones.md) gives a common route: 14 background and preliminaries milestones establish stabilizer codes, sequential measurement, erasure recovery, local geometry and statistics; 16 innovation milestones develop the diagnostic protocol and its limitations. The [learning overview](learning/README.md) and [LLM reading guide](llms.txt) connect these routes to their authoritative proofs.

## Reproduce the finite checks

From the repository root, run:

```bash
python3 verification/run_all.py
```

The suite uses Python's standard library. It independently checks geometry, sparse mask collisions, the exact Shor-code word and history calculations, separated-site gauge dynamics, and readout-noise and classical-oracle probability identities. The written proofs establish the general statements and uniform asymptotic bounds; finite checks do not establish a fault-tolerance threshold.

## Scope

The loss set is fixed throughout the diagnostic window. It is an actual removal of data carriers, not a maximally mixed replacement that still participates in gates. Check backaction is ideal and only its classical report may be flipped independently. The interface supplies the original positive pure-X/pure-Z CSS checks and not arbitrary mixed check products, coherent controlled-check loops, or separate detection of absent carriers. Final recovery of the logical factor and re-encoding into physical sites are distinct from diagnostic layer cost.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
