# Exact localization on surface-code geometry

The complete commutation signature of [invariant.md](invariant.md) need not determine every correctable mask on an arbitrary CSS code. For the ordinary square toric code and the rotated planar patch below, it reduces to a connected graph of pairwise data-site parities. This supplies an efficient inversion algorithm and, under a correctability promise, removes the otherwise unavoidable complement ambiguity.

## Square toric code

Take an integer side length $`d\ge 3`$, periodic coordinates $`(x,y)\in\mathbb Z_d^2`$, and $`n=2d^2`$ data qubits on lattice edges. Label the horizontal edge from $`(x,y)`$ to $`(x+1,y)`$ by $`h(x,y)`$ and the vertical edge from $`(x,y)`$ to $`(x,y+1)`$ by $`v(x,y)`$. Use all positive star and plaquette checks, including the usual redundancies. For later examples the supports of the star $`A_{x,y}`$ and face $`B_{x,y}`$ are

```math
\begin{aligned}
\mathrm{supp}(A_{x,y})&=\{h(x,y),h(x-1,y),v(x,y),v(x,y-1)\},\\
\mathrm{supp}(B_{x,y})&=\{h(x,y),h(x,y+1),v(x,y),v(x+1,y)\}.
\end{aligned}
```

Every star and face incident at that star's vertex overlap in exactly two edges $`e,f`$; all other star–face pairs have disjoint support. If $`\ell_e\in\mathbb F_2`$ records whether edge $`e`$ is lost, the punctured commutator bit on this pair is

```math
c_{ef}=\ell_e+\ell_f\pmod 2.
```

Form the **data parity graph** whose vertices are the original data edges and whose graph edges join the two data edges in every incident star–face overlap. This is distinct from the check-interaction graph (whose vertices are checks). Each graph edge carries the commutator bit of its associated check pair.

### Connectivity

The square lattice is connected, and its line graph is therefore connected. Two data edges incident at a common vertex in perpendicular directions are consecutive sides of a face and joined by a data parity graph edge. If two are incident and parallel, there is a perpendicular edge incident to the same lattice vertex, so the pair is connected by two data parity graph edges. Hence every line-graph path can be replaced by one in the data parity graph. The latter is connected. In particular, this uses the full local check list rather than an arbitrarily reduced independent generating set.

## Rotated planar patch

For a standard rotated patch with odd integer side $`d\ge 3`$, place data qubits at $`(i,j)`$ with $`0\le i,j\le d-1`$. We specify the orientation to make the edge-connectivity argument independent of a drawing; exchanging the two coordinate axes gives the equivalent exchanged boundary convention.

- For each interior unit square with lower-left coordinates $`(i,j)`$, $`0\le i,j\le d-2`$, add the weight-four check on its four corners. Use $`X`$ for even $`i+j`$ and $`Z`$ for odd $`i+j`$.
- Extend the checkerboard to squares immediately outside the patch. On the boundaries at fixed first coordinate, retain just the outside $`X`$ squares touching two data sites: $`i=-1`$ or $`d-1`$, with $`0\le j\le d-2`$ and even $`i+j`$.
- On the boundaries at fixed second coordinate, retain just the outside $`Z`$ squares touching two data sites: $`j=-1`$ or $`d-1`$, with $`0\le i\le d-2`$ and odd $`i+j`$.

Each outside check acts only on the indicated two sites of the patch. This is the checkerboard with alternating weight-two boundary checks; each present opposite-type pair overlaps on zero or two data sites. Indeed, squares sharing a corner but no edge have the same color. Opposite colors that overlap along a common edge within the data patch share its two data sites. At a corner the adjacent outside squares have the same color, so exactly one is retained by the boundary-type rule. This patch has a nontrivial logical pair: a pure-$`X`$ line along the first coordinate and a pure-$`Z`$ line along the second. They intersect once and each has even overlap with every check of the opposite type. The conventional code encodes one logical qubit; only the existence of such an anticommuting pair is required for the correctable-mask selection below.

As for the toric code, form a graph on the data sites by joining the two sites of each overlapping opposite-type check pair. The pair bit is the binary sum of the loss indicators at its endpoints.

### Connectivity, including boundaries

Every data-grid edge away from the perimeter separates two interior unit squares of opposite type. Their shared edge gives exactly its two data endpoints in the parity graph. Thus the strictly interior vertices are connected. Even for $`d=3`$ the interior is nonempty. Every noncorner boundary data site attaches to an interior vertex via the grid edge pointing into the patch, which is off the perimeter and therefore belongs to the parity graph.

At each corner, the outside squares adjacent to its two perimeter edges have the same checkerboard color. Exactly one of them is retained as a weight-two check, because the two adjacent boundary types are different. It has an opposite-type interior-square neighbor sharing that perimeter edge. This pair supplies a graph edge attaching the corner to the next boundary data site, which is not a corner because $`d\ge 3`$. All corners are therefore connected to the interior as well. The full data parity graph is connected.

These arguments establish connectivity for the specified local lists and boundary convention. They do not assume that an arbitrary set of generators selected for algebraic independence retains the same parity graph.

## Inversion and the global complement

For either connected data parity graph, fixing an arbitrary root vertex to value zero determines the trial indicator $`\widehat\ell`$ uniquely by propagating the equation $`\widehat\ell_f=\widehat\ell_e+c_{ef}`$ along any spanning tree. Testing every remaining graph edge verifies consistency. If any test fails, the estimated signature is not a valid gradient of a binary mask on that graph.

When the commutator bits are correct, exactly two solutions exist:

```math
\widehat\ell\qquad\text{and}\qquad \widehat\ell+\mathbf 1.
```

To prove this, the binary difference of two solutions is constant along each graph edge, hence constant on the connected graph. Conversely, flipping every site leaves each observed parity unchanged. The spanning-tree traversal and consistency checks cost $`O(n)`$ operations because the graph has bounded degree and $`O(n)`$ edges.

If the mask has weight at most a known $`t\lt n/2`$, exactly one of the two solutions can satisfy this promise. Taking the smaller side is thus sufficient (and a violation of the weight promise can also be detected). This resolves all sparse masks, including uncorrectable ones as a diagnosis task; logical recovery is guaranteed only for correctable masks.

### Selection under a correctability promise

A numerical sparsity promise is not needed for uniqueness if the actual mask is promised to be erasure-correctable and the code encodes at least one logical qubit. For a code with $`k\ge 1`$, a loss mask and its complement cannot both be correctable. If they were, cleaning one member of a canonical anticommuting logical pair away from the first mask and the other away from its complement would produce anticommuting logical representatives on disjoint supports, which is impossible. This uses the cleaning argument in [invariant.md](invariant.md). Therefore exactly one side of the recovered partition is correctable when the true mask is correctable.

A general classical selection algorithm uses the erasure criterion. From a binary generator matrix for $`S`$, compute the two dimensions

```math
\begin{aligned}
\dim(S\cap V_L)&=\dim S-\mathrm{rank}(\pi_R S),\\
\dim(S^\perp\cap V_L)&=2|L|-\mathrm{rank}(\pi_L S).
\end{aligned}
```

Because the first subspace is contained in the second, equality of these dimensions is equivalent to correctability. Gaussian elimination gives a polynomial-time check for either candidate, without any further quantum measurement. The same test applies on the planar patch. The sparse-side selection itself needs only the linear-time graph traversal.

### Linear-time selection on the square torus

For the toric code the correctability test also admits a linear-time topological version. The $`Z`$ component of a Pauli supported in $`L`$ commutes with all stars precisely when its occupied edges form a binary cycle in the primal lattice. It is then a stabilizer if its cycle is a sum of face boundaries, equivalently if its homology class in the torus is zero over $`\mathbb F_2`$. The analogous statement holds for $`X`$ components and cycles in the dual lattice. The two CSS components can be tested separately: a nontrivial commuting logical has a nontrivial primal or dual class. This is the usual surface-code chain description, with the two winding parities giving the homology class.

For explicit computation, consider the subgraph of the primal lattice containing all lost edges and assign each edge a two-bit label marking whether it crosses each of the two periodic seams. The sum of its labels over a cycle gives the two winding parities. Within every connected component choose a spanning tree and compute each vertex's two-bit potential by summing labels along the tree path from the root. For an off-tree edge $`uv`$ with label $`\lambda_{uv}`$, the two-bit vector

```math
\mathrm{potential}(u)+\lambda_{uv}+\mathrm{potential}(v)
```

is the winding parity of the associated fundamental cycle. The fundamental cycles span the cycle space over $`\mathbb F_2`$, so every lost cycle is homologically trivial if and only if every such vector vanishes. Repeat on the dual lattice, whose lost edges are the edges dual to sites in $`L`$. Either nonzero result gives a supported logical and hence an uncorrectable loss. If both tests vanish, the erasure criterion holds. Each forest and edge scan takes $`O(n)`$ time on the bounded-degree lattice; thus both complement selection and signature inversion can be linear-time on the torus even without the numerical sparsity promise. The classical decoding/reload of the *remaining quantum state* is a different operation, not included in this classification time.

## A strict difference from random-check vertex summaries

A loss mask can make several punctured checks exhibit random outcomes. In [Nishio et al.](https://arxiv.org/abs/2607.29603v2), the parity information defines a random-check vertex summary: it records whether a check is incident to at least one odd commutator, but not which pair is odd. The following exact example shows why acquiring the pair bits can distinguish masks with the same such vertex summary. It is not a claim that every possible passive *full history* has the same information as that summary.

Take the square torus above with $`d\ge4`$ and the two masks

```math
\begin{aligned}
L_1&=\{h(0,0),h(-1,1),v(-1,1)\},\\
L_2&=\{h(0,0),v(0,0),v(-1,1)\}.
\end{aligned}
```

Each contains three edges, fewer than the toric-code distance $`d`$. To recall the geometry of the distance, a nontrivial primal or dual cycle must wind around the torus, crossing a full periodic direction, and uses at least $`d`$ edges. Consequently all losses of weight three for $`d\ge4`$ are correctable. The example is therefore not using an uncorrectable mask to create ambiguity.

For a mask $`L`$, let $`R_X(L)`$ be the set of star coordinates incident to at least one odd pair and $`R_Z(L)`$ the analogous set of face coordinates. Substituting the two masks into the support formulas at the start gives identical vertex summaries:

```math
\begin{aligned}
R_X(L_1)=R_X(L_2)&=\{(0,0),(0,1),(1,0),(-1,1),(-1,2)\},\\
R_Z(L_1)=R_Z(L_2)&=\{(0,0),(0,-1),(-2,1),(-1,0),(-1,1)\}.
\end{aligned}
```

Nevertheless their commutator bits differ. Specifically, the star $`A_{0,0}`$ and face $`B_{0,0}`$ intersect on $`h(0,0)`$ and $`v(0,0)`$. Exactly the former is lost in $`L_1`$, whereas both are lost in $`L_2`$. Thus that pair anticommutes only for $`L_1`$. A pair-specific temporal experiment distinguishes the masks, and exact recovery of all pair bits identifies them uniquely under the sparsity or correctability promise. The separation is at the level of the compressed random-check vertex statistic itself, independently of the statistical classifier used to estimate that statistic.

The measurement layers needed to learn the pair bits are analyzed in [depth.md](depth.md), and their logical-state preservation in [invariant.md](invariant.md). The geometry proofs are independent of how accurately an ordinary fixed syndrome schedule may happen to estimate losses in a particular noisy device.
