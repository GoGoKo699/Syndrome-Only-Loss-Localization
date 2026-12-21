# Model and exact claims

A stabilizer-code memory has an unknown set of persistently missing data carriers. Its usual check meters remain available, but a gate incident on a missing carrier no longer couples it to the meter. The task is to locate the entire loss set from prescribed check measurements on the same encoded block, without a loss flag or a separate loss-detection unit. This page fixes the access model, the active measurement protocol, and the resources and quantifiers of the results.

## Why order matters

For ordinary Pauli noise on present carriers, the stabilizer observables still commute. In the loss model, deleting tensor factors can instead reverse a pair's commutation sign. Loss-induced fluctuations in stabilizer reports and the parity criterion for the effective commutators are established ingredients; see the [related work](../references/RELATED_WORK.md). The question addressed here is whether the existing meters, *deliberately ordered*, can acquire the pair-resolved information rather than only the set of fluctuating checks.

A pair whose truncated operators commute may give a stable repeated sign; one whose truncated operators anticommute forces a disturbance under an intervening measurement. The [complete invariant](invariant.md) determines when those pair bits contain all the available information, the [geometry](geometry.md) identifies precisely what masks they resolve on two surface-code layouts, and the [depth theorem](depth.md) prices the required measurement window.

## Encoded input, missing sites, and supplied checks

Let $`n`$ denote the number of original data qubits and let the supplied CSS list consist of positive pure-X checks $`X_1,\ldots,X_{m_X}`$ and positive pure-Z checks $`Z_1,\ldots,Z_{m_Z}`$. Each check is a tensor product of identities and the indicated single-qubit Pauli with overall sign plus. All original checks commute and their simultaneous positive eigenspace is the code space. The list may include redundant checks. It is the actual list available for measurement; measuring a different product of its members is not an additional free primitive.

The input is an arbitrary unknown encoded state $`\rho`$, possibly entangled with an untouched reference. The unknown fixed set $`L\subseteq\{1,\ldots,n\}`$ of lost sites is traced out before the diagnostic window, leaving $`R=L^c`$ and survivor state $`\rho_R=\mathrm{Tr}_L\rho`$ (with the reference also retained if present). For any original listed check $`A`$, its effective observable $`A'_L`$ is obtained by deleting every tensor factor indexed by $`L`$, with the positive sign convention retained. Its effective observable may be the identity.

This is an ideal non-entangling absent-carrier model. A gate to a missing data carrier is assumed to act trivially on surviving factors of the check meter circuit, with no additional Pauli error or loss-dependent unknown sign. It is not the model of replacing a lost carrier by a maximally mixed qubit that still participates in gates. It does not include newly occurring loss, faulty surviving data or absent meters during the diagnostic protocol.

A mask is **correctable** if erasure of its sites with their locations known is correctable by the code. With phase-free binary Pauli space $`V=\mathbb F_2^{2n}`$, stabilizer subspace $`S`$ and supported subspace $`V_L`$, the condition is

```math
S^\perp\cap V_L=S\cap V_L.
```

Here $`S^\perp`$ denotes symplectic orthogonality. This mathematical property is a possible promise, not an available location flag. Correctability and localization are different questions: a loss may be locatable without being correctable, and an intrinsically correctable loss may be impossible to locate under a restricted measurement interface.

## Allowed measurement and classical reports

A chosen check is a projective Lüders instrument on the survivors. For true sign $`a\in\{+1,-1\}`$, its projector is

```math
P_a(A'_L)=\frac{I+aA'_L}{2}.
```

The unnormalized conditional state is $`P_a\rho_R P_a`$ and its trace is the outcome probability. In addition to the quantum projection, the apparatus reports a classical sign. It reports the true sign with probability $`1-p`$ and the opposite sign with probability $`p`$, independently for every readout. The rate $`0\le p\lt1/2`$ is known. Classical flips affect only the report, not the physical instrument. Perfect readout corresponds to $`p=0`$.

A protocol can select the next original check using earlier reports and its private classical randomness. It may perform measurements in parallel when the projective instruments commute, and it ultimately outputs a loss mask. Its complete classical transcript can include all the check labels, choices, and reports. No fresh encoded copy need be supplied during the protocol. The permitted quantum operations are the stated check measurements, not arbitrary operations on the survivors. In particular the interface excludes coherent controlled-check commutator circuits, new mixed-Pauli stabilizer-product measurements, or direct tests of site occupation. An abstract classical decoder is allowed; recovery of the encoded quantum information after diagnosis is accounted for separately.

A **measurement layer** allows each check in the supplied list to be measured at most once, with arbitrary order and adaptivity within that budget in the converse. This implies a bound on measurements involving any one physical site. The constructions explicitly implement parallel layers of compatible ordinary check extractors with bounded local gate depth. A hard layer budget is a worst-branch budget, not an expected stopping time. A protocol may finish earlier on some histories.

## R1. Active acquisition of the pair signature

Let $`\ell\in\mathbb F_2^n`$ be the binary indicator vector of $`L`$. Define the binary overlap matrix $`M`$ with one row per original X,Z check pair; its row contains a one at each site common to their original supports. Original commutativity makes every row have even weight. The truncated check commutation signature is

```math
\begin{aligned}
(K_L)_{ij}
&=\sum_{q\in L}\mathbf 1\{q\in\mathrm{supp}(X_i)\cap\mathrm{supp}(Z_j)\}\pmod2,\\
X_i'Z_j'&=(-1)^{(K_L)_{ij}}Z_j'X_i',\\
C_L&=\begin{pmatrix}0&K_L\\K_L^T&0\end{pmatrix}.
\end{aligned}
```

Equivalently the flattened pair bits are $`M\ell`$. Zero rows need not be probed.

For any selected pair set $`A=X_i'`$, $`D=Z_j'`$. First measure $`A`$, then measure $`D`$, then measure $`A`$ again. All three measurements are on the same surviving block. If $`A,D`$ commute, the intervening projector preserves the first eigenspace and the first and final true signs agree with probability one. If they anticommute, after the middle measurement the conditional state lies in a $`D`$ eigenspace. Conjugation by $`D`$ reverses $`A`$, so this state's expectation of $`A`$ is zero. The last true sign is fair even given the first two true outcomes.

| Mismatch statistic | Commuting pair | Anticommuting pair |
|---|---:|---:|
| Probability true first and last signs differ | $`0`$ | $`1/2`$ |
| Probability reported first and last signs differ | $`2p(1-p)`$ | $`1/2`$ |

The same probabilities hold conditional on the history entering a probe, with no assumptions on the unknown entering state. The reported laws differ for every allowed $`p`$. Repetition estimates the pair bit to arbitrarily small error; deterministic finite-shot identification is not claimed.

For bounded check weight $`w`$ and bounded site incidence $`\Delta`$, the number of potentially nonzero rows is at most $`n\binom{\Delta}{2}`$. If $`|L|\le t`$ there are at most $`\binom{\Delta}{2}t`$ odd rows because every odd row contains a lost site. Pair probes on disjoint support unions can run in parallel. Their conflict graph has bounded degree: each union contains at most $`2w`$ sites; any site belongs to at most $`\Delta`$ checks, each with at most $`w(\Delta-1)`$ other overlapping checks. Greedy coloring supplies a constant number of parallel-probe colors for bounded $`w,\Delta`$. In noiseless reporting, declaring odd after any observed mismatch gives zero false positives and at most $`2^{-r}`$ false-negative probability after $`r`$ repetitions. With

```math
r=\left\lceil
\log_2\frac{\max(1,\binom{\Delta}{2}t)}{\delta}
\right\rceil
```

a union bound learns the entire signature with probability at least $`1-\delta`$ in $`O(\ln((t+1)/\delta))`$ layers and $`O(n\ln((t+1)/\delta))`$ measurements. Inverting a general overlap matrix on a promise family is a separate classical problem. The [toric depth proof](depth.md) organizes probes using same-type layers, treats noisy reports, and establishes matching lower bounds.

## R2. Complete information and identifiability

Fix the given positive pure CSS check list and a common known report noise $`0\le p\lt1/2`$. For two **correctable** masks $`L,\widetilde L`$, all their finite adaptive original-check measurement transcripts have identical distributions for every encoded input if and only if

```math
C_L=C_{\widetilde L}.
```

This characterizes observable equivalence for the measurement model on correctable masks. A promised family of correctable masks is consequently identifiable to arbitrary accuracy precisely when the binary map $`M`$ is injective on that family. For all masks of weight at most $`t`$, the *pair signature* is injective precisely when $`\ker M`$ contains no nonzero word of weight at most $`2t`$. The corresponding operational impossibility conclusion relies on collisions of correctable masks, not on arbitrary uncorrectable masks. The nine-qubit Shor-code example in [invariant.md](invariant.md) exhibits two distinct correctable masks with the same matrix and hence indistinguishable histories, despite each being recoverable with its flag supplied.

Full proof: [Measurement invariant](invariant.md).

## R3. Surface-code identification and logical state

For the full local check lists of the square toric code (side $`d\ge3`$, $`n=2d^2`$) and the specified rotated planar patch (odd side $`d\ge3`$, $`n=d^2`$), each nonzero overlap row contains precisely two data sites. These rows give the edges of a connected data parity graph. Consequently

```math
M\ell=M\widetilde\ell
\quad\Longleftrightarrow\quad
\widetilde\ell=\ell\ \text{or}\ \widetilde\ell=\ell+\mathbf 1.
```

A consistent pair table can be reconstructed up to complement by one spanning-tree traversal and consistency scan. If the mask is known to have weight at most $`t\lt n/2`$, choose the smaller side. If instead it is promised to be correctable, only one complementary mask can be correctable in a code encoding a nontrivial logical qubit. The two sides can be tested with the stabilizer erasure criterion, or with a linear-time homology test on the square torus. The general planar correctable-side selection need only be polynomial-time; the sparse-side inversion on either graph is linear-time. The proof also gives an explicit toric pair of equal-weight correctable masks with identical random-check vertex summaries but distinct pair bits.

Conditional on every nonzero-probability diagnosis history of a correctable mask, the logical state is unchanged. Cleaned representatives of all logical Pauli operators act only on the survivors and commute with every supplied punctured-check measurement. The survivor system factors into a logical subsystem and an auxiliary subsystem; the instruments act only on the latter. This does not mean that the altered physical stabilizer code space remains intact. With the true mask supplied or correctly estimated, an ideal erasure decoder can extract the logical subsystem. An all-trial ideal decoder whose mask error is at most $`\delta`$ has logical half-diamond error at most $`\delta`$, counting failures rather than postselecting.

Full proofs: [Surface-code geometry](geometry.md) and [Logical preservation](invariant.md#the-probes-preserve-the-logical-state).

## R4. Optimal toric measurement depth

Let $`d\ge12`$ and $`n=2d^2`$. Let $`1\le t\lt n/2`$, $`0\lt\delta\le1/8`$, $`0\le p\lt1/2`$. The minimum hard layer budget guaranteeing exact localization with error at most $`\delta`$ for each mask of weight at most $`t`$ and arbitrary encoded input is

```math
T_{\mathrm{opt}}(n,t,p,\delta)
=\Theta\!\left(
 \ln\frac{t+1}{\delta}
 +\frac{\ln(n/\delta)}{D(p)}
\right),
\qquad
D(p)=(1-2p)\ln\frac{1-p}{p},
```

where $`D(0)=+\infty`$. The constants are uniform in this parameter range. The converse also holds on a correctable subclass; the upper bound applies to all sparse masks. The optimal order law remains true when the allowed masks are required to be correctable in addition to the sparsity promise. On the square torus the construction uses same-type check layers with the original local meters, a fixed plaquette-color schedule, and classical pair comparisons. The converse permits arbitrary adaptive original-check scheduling under the layer budget. The matching law is for the square torus, not claimed for the rotated patch or arbitrary CSS codes.

Full proof and finite bounds: [Depth theorem](depth.md).

## Resource distinctions

| Resource | Meaning |
|---|---|
| Check list | The known original CSS observables, possibly with redundancy; fixed throughout the diagnostic. |
| Measurement layers | Each original check can be read at most once per layer; the protocol supplies parallel schedules with ordinary local gate subslots. |
| Individual extractions | Every attempted projective check measurement, meter preparation, report and remeasurement is counted. |
| Classical processing | Extraction of pair signatures and solving the binary inference problem. Sparse surface-code inversion is linear-time once the pair bits are known. |
| Encoded copies | One existing code block; neither additional encoded copies nor independent re-preparations are required by the probes. |
| Recovery | Mask-conditioned logical extraction, any physical re-encoding, replacement, and ordinary fault correction are not included in diagnosis depth. |

The depth and information results assume persistent loss with ideal projective backaction and independent classical reporting noise. They are not claims about a continuously changing loss set, noisy entangling gates, comparison with a particular hardware decoder, or full circuit-level fault tolerance.

[Scientific index](README.md) · [Related work](../references/RELATED_WORK.md) · [Verification](../verification/README.md)
