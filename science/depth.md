# Optimal loss-localization depth on the square torus

[Model](model.md) · [Measurement invariant and logical preservation](invariant.md) · [Surface-code geometry](geometry.md)

A loss changes which check measurements disturb each other. In the square toric code, accessing that pair-resolved disturbance turns loss localization into inference of a binary mask on a connected graph. Here we count the measurement time needed to infer the **entire** mask, not merely to announce that some loss probably occurred.

## 1. The resource law

Use the full list of the ordinary weight-four star and plaquette checks, including the two redundant checks of the square toric code. For integer side length $`d`$, there are $`n=2d^2`$ data qubits and $`n`$ checks. The loss mask remains fixed throughout the measurement window and contains at most $`t`$ lost data qubits. The permitted primitive is the ideal projective measurement of an original check on the surviving data. Its reported sign is flipped independently with known probability $`p`$. A measurement layer allows at most one measurement of each original check; independent checks can be extracted in parallel. The converse permits arbitrary adaptive choice and ordering of the checks within this budget. It does not permit a coherent controlled-check commutator, direct detection of missing carriers, other data operations, or measurements of newly chosen long stabilizer products.

Define the divergence of a binary symmetric channel's two output laws, in natural logarithms,

```math
\begin{aligned}
D(p)&=(1-2p)\ln\frac{1-p}{p}, &&0\lt p\lt\tfrac12,\\
D(0)&=+\infty.
\end{aligned}
```

**Theorem (uniform depth crossover).** Let $`d\ge12`$, $`1\le t\lt n/2`$, $`0\lt\delta\le1/8`$ and $`0\le p\lt1/2`$. The minimum hard worst-branch layer budget for exact mask localization with error at most $`\delta`$ for every admissible mask and encoded input satisfies

```math
T_{\mathrm{opt}}(n,t,p,\delta)
=\Theta\!\left(
 \ln\frac{t+1}{\delta}
 +\frac{\ln(n/\delta)}{D(p)}
\right).
```

The constants are absolute over the stated regime; the term with denominator $`D(0)`$ is interpreted as zero. The upper bound identifies every mask with weight at most $`t`$, whether or not it is correctable. The converse holds even on a subclass of correctable masks, so the same resource law holds when the promise restricts the mask to be correctable. For a correctable true mask the diagnostic itself preserves the encoded state, including reference correlations ([proof](invariant.md)); decoding conditional on the inferred loss mask is a separate operation.

Consequently, perfect reports permit constant layer depth for one loss at fixed confidence as the lattice grows. At any fixed positive readout-error probability, exact localization of even one possible loss needs logarithmic depth in the lattice size. The two regimes are connected by the displayed crossover, not by treating all nonzero noise strengths as one fixed rate.

## 2. Extracting all corner parities with the same check meters

Write $`A_v`$ for an X-star and $`B_f`$ for a Z-plaquette. If $`v`$ is a corner of $`f`$, the checks overlap on precisely two data edges; denote the punctured checks by $`A_v'`$ and $`B_f'`$. Their commutator parity is the XOR of the two loss bits ([geometry](geometry.md)). Each data edge belongs to four corner pairs. Thus the number of nonzero corner parities is at most $`4t`$ and the total number of pairs is $`4d^2=2n`$.

Color plaquettes so that no two of the same color share a star corner. The conflict graph has degree at most eight, so greedy coloring gives $`c\le9`$ colors. For each color, perform these three check layers on the *same* encoded block:

1. Measure every original X-star.
2. Measure the Z-plaquettes of this color.
3. Measure every original X-star again.

Every star incident on a measured plaquette is incident on precisely one plaquette of that color. A star measurement commutes with all the other selected plaquettes, even after puncturing. Within each check type all punctured observables commute. Repeat the entire color schedule $`r`$ times. A particular corner contributes one mismatch bit per repetition, the comparison of its first and last star signs. Distinct corners may use correlated mismatch bits; the error analysis never assumes independence *between* corners.

### Conditional distribution of a single corner

Consider any conditional state entering a three-layer block, including any state obtained by preceding measurements. Let $`a`$ be the first ideal star sign. After the first layer the state lies in the $`a`$ eigenspace of $`A'`$. If the selected punctured plaquette $`B'`$ commutes with it, all intervening projectors preserve that eigenspace, and the final ideal sign is $`a`$ with certainty. If they anticommute, condition on the selected plaquette outcomes. The state lies in an eigenspace of $`B'`$, and

```math
 B'A'B'=-A',
\qquad
\langle A'\rangle=\langle B'A'B'\rangle
=-\langle A'\rangle=0.
```

The last star's marginal ideal sign is therefore fair, even conditioned on the entire previous record up to the last star layer. Measuring all stars together does not change this marginal because their projectors commute. This also proves the assertion if $`A'`$ is the identity: in that case only the commuting branch is possible. The ideal mismatch distribution is Bernoulli with parameter zero or one half, respectively.

For report flips of probability $`p`$, the first and last reports are distinct meter readouts with independent flips. For a commuting corner their reported mismatch probability is

```math
q=2p(1-p).
```

For an anticommuting corner it is still one half. Both statements hold conditional on any history preceding this pair's block. We deliberately use separate first and last reports for each block, rather than sharing an endpoint with the next trial. Iterating these conditional probabilities makes the $`r`$ mismatch samples for any **fixed** corner independent Bernoulli draws with the indicated parameter. This marginal independence suffices for the tail bounds and a union bound.

## 3. Finite upper bounds

### Perfect readout

Declare a corner odd if at least one mismatch is observed. There are no false positives; a true odd corner is missed with probability $`2^{-r}`$. Choose

```math
r=\left\lceil\log_2\frac{4t}{\delta}\right\rceil .
```

The union bound over at most $`4t`$ odd corners gives global parity error at most $`\delta`$. The connected-graph decoding step reconstructs the two complementary binary assignments by path propagation. The promise $`t\lt n/2`$ selects the smaller assignment uniquely. If the observed parities are inconsistent or violate the promise, the algorithm returns a fixed fallback; it need not postselect. Its layer budget is $`3cr`$.

### Small positive report noise

For $`0\lt p\le1/32`$, use the same schedule and classify a corner as odd if its empirical mismatch frequency is at least one quarter. Define binary relative entropy

```math
K(a\Vert b)=a\ln(a/b)+(1-a)\ln((1-a)/(1-b)).
```

Here $`q\le1/16\lt1/4`$. The binomial relative-entropy Chernoff bound gives false-positive probability at most $`\exp[-rK(1/4\Vert q)]`$ for a commuting pair, and miss probability at most $`\exp[-rK(1/4\Vert1/2)]`$ for an anticommuting pair. For example, the upper-tail bound follows by applying Markov's inequality to $`\exp(\lambda\sum_j Y_j)`$ and minimizing over positive $`\lambda`$; for a lower tail minimize with the sign reversed. Both denominators below are strictly positive. Choose

```math
r=\max\left\{
 \left\lceil\frac{\ln(4n/\delta)}{K(1/4\Vert q)}\right\rceil,
 \left\lceil\frac{\ln(8t/\delta)}{K(1/4\Vert1/2)}\right\rceil
\right\}.
```

The first bound controls the total false-positive probability by $`\delta/2`$ using at most $`2n`$ pairs; the second controls the total miss probability by $`\delta/2`$ using at most $`4t`$ odd pairs. The layer budget is again $`3cr`$.

This estimate is uniform even when $`p`$ tends to zero with system size. Indeed, denoting binary entropy in nats by $`H(a)=-a\ln a-(1-a)\ln(1-a)`$, we have

```math
\begin{aligned}
K(1/4\Vert q)
&\ge\tfrac14\ln(1/q)-H(1/4)\\
&\ge\tfrac14\ln(1/p)-\tfrac14\ln2-H(1/4)\\
&\ge c_0\ln(1/p)\ge c_0D(p),\\
c_0&=\frac{\ln2-H(1/4)}{\ln32}>0 .
\end{aligned}
```

The last step uses $`D(p)\le\ln(1/p)`$, and the penultimate step uses $`\ln(1/p)\ge\ln32`$. Thus the small-noise schedule gives exactly the required order without a noise-dependent hidden constant.

### Reports close to random

For $`1/32\le p\lt1/2`$ there is a sharper approach than comparing just one noisy report at each end of the block. Set $`\kappa=1-2p`$ and take an odd integer

```math
m\ge\frac{2\ln8}{\kappa^2}
```

as small as possible. Replace each all-X layer in the three-layer block by $`m`$ consecutive all-X extractions. Do not insert any other checks into these repeats. The underlying star sign cannot change within an all-X block, so majority decoding of its $`m`$ reports estimates it with error

```math
e\le\exp(-m\kappa^2/2)\le1/8.
```

This is Hoeffding's inequality for independent report flips; the odd count avoids ties. All measurements and their time are counted. A commuting corner now has the same underlying sign in both X blocks, and the two estimated signs differ with probability at most $`2e\le1/4`$. The reports in the two blocks are independent conditional on the ideal signs. An odd corner instead has a fair second underlying sign conditional on the first, so the majority mismatch remains fair: a sign-symmetric majority followed by comparison with any previous result preserves unbiasedness. Both assertions hold conditional on the preceding blocks.

Use threshold three eighths. For a single corner either type of error is at most $`\exp(-r/32)`$ by Hoeffding, since the gap from the threshold is at least one eighth. Equivalently the conditional bounds can be iterated in the exponential moment. Set

```math
r=\left\lceil32\ln(2n/\delta)\right\rceil .
```

The whole parity table is then correct with probability at least $`1-\delta`$ and the layer budget is $`c(2m+1)r`$. To relate this to the theorem uniformly, use

```math
D(p)=2\kappa\int_0^{\kappa}\frac{du}{1-u^2},
\qquad
2\kappa^2\le D(p)\le\frac{512}{31}\kappa^2,
```

where the final inequality uses $`\kappa\le15/16`$. This gives $`m=O(1/D(p))`$ with an absolute constant in this range and proves the stated upper bound. No syndrome re-preparation or independent copy of the unknown logical state has been used.

## 4. A correctable hard family for all adaptive protocols

Consider the candidate horizontal data edges

```math
Q=\{h(3i,3j):0\le i,j\lt\lfloor d/3\rfloor\},
\qquad s_0=|Q|=\lfloor d/3\rfloor^2 .
```

Coordinates are modulo $`d`$ and are those of [the geometry convention](geometry.md). No original star or plaquette touches two candidates. For any subset $`L\subseteq Q`$ and nonidentity Pauli supported on $`L`$, choose a nontrivial factor at a candidate; some incident X- or Z-check anticommutes with that factor and touches no other candidate. The Pauli anticommutes with the entire check. The stabilizer erasure criterion therefore makes **every** such subset correctable. This remains true for subsets much larger than the guaranteed distance-minus-one regime because of the geometry of their supports.

In a schedule of depth $`T`$, each candidate's four incident checks are read at most $`m_*=4T`$ times altogether. To lower-bound $`T`$ we can characterize all their accessible measurement records, not just those of the upper-bound schedule.

### Exact separated-site reduction

For a particular mask in the family, an unaffected original check remains in its initial positive eigenspace after loss and commutes with the punctured check list. At a lost candidate the two incident X-checks, when punctured, are identical as operators on the invariant sector of the surviving system: their product is a positive stabilizer supported away from all losses. The same holds for the two incident Z-checks. The X and Z representatives at that candidate anticommute. Representatives at different lost candidates commute, since their original checks commute and have no common support on losses. The unaffected checks and the equality constraints remain fixed during all admissible measurements.

These relations represent one gauge qubit for each lost candidate. The joint state of these gauge qubits is maximally mixed, independently of the encoded logical input. To see this directly, express a nonidentity gauge Pauli word as a product of the chosen punctured check representatives, up to its conventional Pauli phase. Its original unpunctured product is a stabilizer times a phase. Its expectation on survivors is thus, up to another phase, the expectation of a nonidentity Pauli word supported on the lost candidates in the original code state. The latter anticommutes with some check by the separated-support argument and has zero expectation. All nonidentity gauge Pauli moments vanish, proving the claim by the Pauli basis. Alternatively the [complete invariant](invariant.md) gives this reduced transcript model.

It follows that an exact classical simulation of **all** permitted histories is possible for this family:

- At a present candidate every incident check has ideal sign plus. Other unaffected checks also give plus.
- At a lost candidate maintain the last measured type (X or Z) and its sign. On the first measurement, or a change of type, take a fresh fair sign. On remeasurement of the same type retain the cached sign.
- Sign refreshes at distinct lost candidates are independent; measurements elsewhere do not act on this gauge qubit. Apply independent classical report flips at the end if $`p\gt0`$.

Admissible simultaneous projective measurements can be sequentialized within a commuting group without changing their probability law. These rules simulate the algorithm online with its own choices conditioned on the simulated record and its internal randomness. In particular adaptivity does not invalidate the reduction.

## 5. Noiseless information lower bound

Choose $`s=\min(t,s_0)`$ candidates, allowing all their subsets as masks, and use an independent fair prior over the $`s`$ loss bits. Give a putative decoder a **stronger** oracle: for each candidate it receives $`m_*`$ signs up front, with all signs plus if the candidate is present, and independent fair signs if it is lost. Using these samples whenever the preceding exact simulation needs a fresh sign can simulate the physical noiseless protocol, no matter how the latter adapts. The hard depth cap makes $`m_*`$ sufficient. Extra readout noise can also be simulated from these ideal signs using independent flips.

For one candidate, any minus sign certifies loss. If all signs are plus, a Bayes-optimal answer under the independent fair prior is present. The resulting per-candidate error is exactly $`2^{-m_*-1}`$. The posterior factors over candidates, so the optimal full-mask success probability of the stronger oracle is the product

```math
(1-2^{-m_*-1})^s .
```

A physical protocol that succeeds with probability at least $`1-\delta`$ on every allowed mask must also attain that probability under this prior. It cannot outperform the stronger oracle. Using $`1-x\le e^{-x}`$ gives the explicit finite converse

```math
 T\ge\frac14\log_2\frac{s}{2[-\ln(1-\delta)]}.
```

For $`d\ge12`$ we have $`s_0\ge n/32`$; moreover $`t\lt n/2`$, so $`s\ge t/16`$. Since $`t+1\le17s`$ and $`\ln(s/\delta)\ge\ln8`$, we have $`\ln((t+1)/\delta)\le(1+\ln17/\ln8)\ln(s/\delta)`$. This proves an absolute-constant $`\Omega(\ln((t+1)/\delta))`$ bound. For instance, $`-\ln(1-\delta)\le8\delta/7`$ and $`\ln(s/\delta)\ge\ln8`$, so the right-hand side is bounded below by a fixed positive multiple of $`\ln(s/\delta)`$. This converse also holds for nonzero report noise.

## 6. Additional noisy-information lower bound

Suppose $`0\lt p\lt1/2`$. We can grant a different stronger oracle: for every candidate in $`Q`$ it supplies $`m_*`$ independent BSC($`p`$) reports of that candidate's true loss bit $`b_q`$, already available before any check. This oracle is more informative than the punctured-check reports, for the following reason.

In the classical simulation of Section 4, generate the *potential* gauge signs as if each candidate were lost, using fresh independent fair signs for first measurements and type changes, and caching for same-type repeats. These potential coins do not depend on the true mask. Use sign bit zero for plus and one for minus. The actual ideal sign bit is the product of the potential sign bit and $`b_q`$. When the potential sign is zero, generate a fresh BSC($`p`$) report of zero independently of the oracle. When the potential sign is one, use the next unused BSC report of $`b_q`$ supplied by the oracle. All other check reports are independently flipped plus signs. There are never more than $`4T`$ samples demanded at any one candidate. Each new sample used is independent of past samples conditional on the mask, so this simulates the adaptive physical history exactly.

The oracle reduction only bounds the projective-check interface. It supplies additional classical information mathematically, not a physical hidden-loss flag, and does not license a lower bound against richer coherent queries.

### Unknown singleton location

Put the uniform prior on a single lost candidate among all $`s_0`$ possibilities. Let $`P_j`$ denote the full stronger-oracle output law for loss at candidate $`j`$, and $`P_0`$ for the intact case. Every coordinate's law agrees with the intact case except the $`m_*`$ samples at the marked coordinate. Additivity and the definition of $`D(p)`$ give

```math
K(P_j\Vert P_0)=m_*D(p).
```

Writing $`\bar P`$ for the average of the singleton laws, the mutual information between the uniformly drawn location and the oracle observations $`Y`$ satisfies

```math
\begin{aligned}
I(J;Y)
&=\frac1{s_0}\sum_j K(P_j\Vert\bar P)\\
&=\frac1{s_0}\sum_j K(P_j\Vert P_0)-K(\bar P\Vert P_0)\\
&\le m_*D(p).
\end{aligned}
```

If the exact-mask estimator has error at most $`\delta`$, it in particular identifies this singleton location with that error. The entropy of the error flag is at most $`\ln2`$, and conditioning on an erroneous location estimate leaves at most $`s_0`$ possible true locations. Fano's inequality and data processing therefore imply

```math
4TD(p)\ge (1-\delta)\ln s_0-\ln2.
```

Since $`d\ge12`$ ensures $`s_0\ge16`$ and $`s_0\ge n/32`$, we have $`\ln s_0\ge(1/3)\ln n`$ and $`\ln2\le(1/4)\ln s_0`$. Hence the right-hand side is at least $`(5/24)\ln n`$. This holds even for the promise $`t=1`$.

### Confidence

A different binary subproblem distinguishes the intact block from loss at a fixed candidate. Each of the two error probabilities must be at most $`\delta`$. Coarse-grain the two full oracle distributions onto the estimator's decision of whether the block is intact. Under $`P_0`$ that event has probability at least $`1-\delta`$ and under $`P_j`$ at most $`\delta`$. Relative-entropy data processing, and monotonicity of the binary divergence for these ordered probabilities, imply

```math
4TD(p)\ge K(1-\delta\Vert\delta)
=(1-2\delta)\ln\frac{1-\delta}{\delta}.
```

The last expression is at least an absolute positive multiple of $`\ln(1/\delta)`$ in the stated regime. Combining this binary bound with the unknown-location bound gives $`T=\Omega(\ln(n/\delta)/D(p))`$. Combining once more with the noiseless information bound in Section 5 proves the lower side of the theorem. The sum rather than the maximum changes only an absolute factor of at most two.

## 7. Physical resources and limits of the theorem

For one check use the ordinary one-qubit meter, prepared in $`|+\rangle`$ for X extraction and in $`|0\rangle`$ for Z extraction. On surviving data edges, use the usual controlled-NOTs from meter to data for X checks, or from data to meter for Z checks. Measuring the meter in its X or Z basis implements precisely the punctured-projector instrument when absent-carrier interactions act as identity and the remaining gates are ideal. The ideal model can also include fixed compensated sign conventions. A false **classical** report changes neither projector nor physical state.

One same-type layer can schedule all its controlled-NOT attempts in at most four gate subslots: the check-data incidence graph for that type is bipartite with degree at most four and therefore has an edge coloring with at most four colors. A selected plaquette color is a subgraph of that extractor. The protocol reuses the existing local meters, with one per original check (including the redundant local checks), and requires no additional loss-detection meters.

In the simple three-layer schedule, the exact number of attempted check extractions is $`r(2c+1)n/2`$, and $`3cr`$ is the layer budget. With majorities of size $`m`$, these become $`r(2mc+1)n/2`$ checks and $`c(2m+1)r`$ layers. A check extraction uses four attempted controlled-NOT slots on its original support, one meter preparation and one readout/reset; counting all attempts includes any incident on lost data. There is at most a constant additional single-qubit basis-change depth per check layer. Thus the diagnostic uses ordinary $`O(nT)`$ check measurements and attempted two-qubit gates, with $`O(n)`$ pre-existing meters and no new gate type. Reporting and reset time must be charged in a physical implementation. Classical processing can accumulate corner counts online, with $`O(nT)`$ elementary updates; decoding the final consistent parity table on the connected graph takes $`O(n)`$ graph operations. The theorem does not include time for sending classical messages across a physical layout.

See [logical preservation](invariant.md): for a correctable true mask the diagnosed block's logical subsystem remains intact in each branch, even though the physical code space can change. When the estimate is correct, known-erasure decoding recovers the logical state. Counting failed estimates, rather than postselecting, incurs at most $`\delta`$ in half-diamond logical error if the final decoding on a known mask is ideal. Costs of this final decoder, qubit replacement, and restoring the original physical code are distinct from diagnostic cost.

**Scope boundary.** The theorem assumes a static loss set, surviving data without other faults, trustworthy projective check backaction, and independent classical reporting noise. It neither establishes a circuit-level fault-tolerance threshold nor accounts for newly lost carriers or faulty measurement ancillas during a window. A gate failure on a surviving carrier need not be a classical report flip. Likewise, the converse does not cover coherent controlled-check loops or direct loss-detection gadgets, which could acquire different information. These are deliberately excluded by the access model rather than asserted impossible.

For a limited robustness extension, if each pair block's observed mismatch law is within $`\eta`$ of the ideal noiseless mismatch law in conditional total variation uniformly over the preceding history, then the conditional mismatch means are at most $`\eta`$ for an even corner and at least $`1/2-\eta`$ for an odd corner. For $`\eta\lt1/4`$, threshold one quarter over $`r`$ blocks gives each tail at most $`\exp[-2r(1/4-\eta)^2]`$. To justify this without assuming independent blocks, iterate the Bernoulli exponential moments using the conditional mean bounds and then apply Hoeffding's estimate. This statement is only about diagnosing a fixed mask under a stipulated local statistical perturbation; it does not prove preservation of logical information under such faults. Deriving an appropriate fault law from a particular hardware circuit and analyzing fault-tolerant logical recovery are additional questions.

[Back to the model](model.md) · [Back to the scientific index](../README.md)
