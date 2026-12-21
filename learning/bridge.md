# From stabilizer syndromes to loss localization

This bridge connects the [selected review](anchor.md) to the project's exact model. It starts with the familiar task of diagnosing an error without reading the encoded state and ends with the distinct task of finding an unknown set of missing carriers.

## 1. Stabilizers are known; the implemented observables need not be

In the intact code, each positive stabilizer has eigenvalue +1 on every codeword. The usual syndrome detects an error on present qubits: the error anticommutes with some known check operators, and it is the **state** that has changed.

A persistent loss is different. The nominal check is still the one selected by the control system, but an absent carrier does not participate in its gates. In the model, the apparatus measures the tensor product obtained by deleting the lost factors of the nominal check. This changes the **operator** itself. An intact X-check and Z-check commute because the number of shared qubits is even. If an odd number of shared factors is lost, their surviving restrictions anticommute.

### Notation and assumptions

| Review concept | Project notation and meaning |
| --- | --- |
| Physical code block | $`n`$ data sites; code input may be entangled with an untouched reference |
| Stabilizer group | Positive pure-X and pure-Z check list, possibly redundant |
| Located erasure | A subset $`L`$ that is correctable if supplied to the decoder; here its location is initially unknown |
| Check measurement | Its restriction to surviving sites, with ideal projective state update |
| Gauge subsystem | Degrees of freedom that a punctured check may disturb without disturbing the logical state |
| Noisy parity | Independent classical sign flips with known probability $`p`$ after projection; not a noisy quantum gate or changing loss pattern |

In the exact model, $`L`$ stays fixed, there are no additional data or ancilla faults, and the only quantum probes are the original listed checks measured with lost tensor factors omitted. A layer measures each listed check at most once. The positive CSS convention is important: arbitrary signed mixed-Pauli measurements are not silently included. See [model](../science/model.md).

## 2. Work an observable-order example

Take a single effective gauge qubit with $`A=Z`$ and $`B=X`$. Begin with an arbitrary density operator. First measure $`A`$ and keep the outcome $`a`$. The state now lies in that eigenspace. Measure $`B`$ and then measure $`A`$ again.

If $`A`$ and $`B`$ commute, the middle projection leaves the state within the same $`A`$ eigenspace. The last sign must be $`a`$.

If they anticommute, the $`B`$ projection makes the subsequent $`A`$ outcomes equiprobable. In the simple one-qubit example, after measuring $`Z`$ then $`X`$, the state is an $`X`$ eigenstate, so a final $`Z`$ sign is fair. More generally the same conclusion follows from the anticommutation of the projectors, even for a correlated entering state.

| Relation | First and last ideal A signs disagree |
| --- | ---: |
| Commuting | 0 |
| Anticommuting | 1/2 |

A disagreement therefore certifies an odd lost overlap; no disagreement in one block does not certify commuting. Repetition reduces the probability of missing an odd pair. The probes can all run on the same surviving data block. The proof and parallel scheduling are in the [model](../science/model.md).

This is a different use of a parity meter from the ordinary syndrome described in the review: measurement **order** is how the operator relation is read out.

## 3. Assemble the pair information into an invariant

Each pair of listed checks has a known binary vector marking the original sites on which their local Pauli factors anticommute. The lost-site indicator is another binary vector. Their binary inner product determines the punctured commutation sign. Collect the inner products for all pairs into a single signature.

It is not automatic that a signature exhausts all information available from repeated quantum measurements. To establish that, write a history probability as a product of projectors. Expand them in words of checks, then commute the words into a fixed order, recording the signs. For correctable loss and positive CSS checks, the resulting word expectations have a particularly rigid form: they vanish outside the commutation radical and equal one on it. The [invariant proof](../science/invariant.md) derives this form and explains why phases and erasure correctability cannot be dropped.

The consequence is stronger than a decoding algorithm: among the promised correctable loss masks, equal signatures mean equal transcript laws for every allowed adaptive schedule. Different signatures have a distinguishing three-measurement probe. The same invariant also reveals why some codes, including a particular Shor-code pair of masks, are intrinsically ambiguous under this measurement interface.

A separate logical-information argument is needed. Erasure correctability allows logical Pauli representatives on the surviving sites. They commute with the punctured checks. Splitting the surviving algebra into logical and gauge factors explains why the measurements may disturb gauge degrees of freedom but still leave the complete logical channel, including reference correlations, intact. This is not the assertion that the physical data remain in their original stabilizer code space.

## 4. Turn topology into a classical reconstruction

The review's surface-code geometry supplies the known supports: a vertex star carries X factors and a face plaquette carries Z factors. A neighboring star and plaquette overlap in two data edges. Label those edges $`e,f`$, and let their loss bits be $`\ell_e,\ell_f`$. The observed anticommutation bit is their parity $`\ell_e+\ell_f`$ modulo two.

Treat each data edge as a vertex of a new classical graph and every such two-site overlap as a graph edge. Recover loss bits by propagating measured pair parities.

For example, on a four-cycle with ordered loss bits $`(1,0,0,0)`$, the consecutive pair parities are $`(1,0,0,1)`$. Starting with zero at the first vertex reconstructs $`(0,1,1,1)`$ instead; starting with one reconstructs the original. These are complements, and no pair parity can distinguish them. With a promise of fewer than half the sites lost, the smaller solution wins. More generally, if there is at least one encoded logical qubit and the true loss is correctable, both complementary subsets cannot be correctable: otherwise disjoint surviving regions would each recover the unknown quantum information.

The example illustrates binary propagation, not a standalone surface-code theorem. The [geometry proof](../science/geometry.md) checks connectivity of the actual toric and rotated-planar overlap graphs and resolves the complement with the correct promise. In particular, on the torus both graph propagation and correctability selection can run in linear classical time using primal/dual seam-winding tests; decoding the remaining quantum state is charged separately. It also compares this richer information with the compressed set of checks that flicker.

## 5. Why the localization depth contains two terms

A noisy readout bit and a random projection outcome are different. If a commuting pair is measured twice with independent report errors, the observed mismatch probability is $`2p(1-p)`$. If the pair anticommutes, the second ideal sign is fair conditional on the past, and a classical sign flip leaves it fair.

For sparse loss, only a bounded multiple of $`t`$ pair parities can be odd. Missing any one of those pairs is a sampling risk even with perfect reports. With nonzero report noise there is also a false-positive risk spread over the full array.

For the torus, the optimal layer depth is

```math
T_{\mathrm{opt}}=\Theta\!\left(\ln\frac{t+1}{\delta}+\frac{\ln(n/\delta)}{D(p)}\right),
\qquad
D(p)=(1-2p)\ln\frac{1-p}{p}.
```

The theorem applies for a square torus of side $`d\ge12`$, $`n=2d^2`$, $`1\le t\lt n/2`$, $`0\lt\delta\le1/8`$ and $`0\le p\lt1/2`$, with absolute constants in the depth bound. The first term comes from the intrinsic random sequence on a lost overlap; the second comes from the information needed to reject spurious flags among many sites. Set $`D(0)=\infty`$, so the second term is zero in the noiseless case. At report rates close to one half, the divergence is proportional to $`(1-2p)^2`$.

The [depth theorem](../science/depth.md) specifies the asymptotic regime, proves the matching upper bounds by scheduling, statistical tests and in-place repetitions, and proves lower bounds by comparing every allowed adaptive schedule with a stronger classical observation interface. Its depth counts actual check-measurement layers, not wall-clock hardware performance or classical decoding time.

The review gives the setting of syndrome acquisition and error correction. The punctured-measurement invariant, graph decoder and depth theorem are new steps supplied by this project's canonical arguments.

[Thirty milestones](milestones.md) · [Learning overview](README.md) · [Scientific account](../science/README.md)
