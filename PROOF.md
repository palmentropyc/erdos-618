# Completing a triangle-free graph of maximum degree d to diameter 2 costs at most nd(log n)^{O(1)} edges, for all d up to n^{1/2−o(1)}

All logarithms are natural. For a triangle-free graph G let **h₂(G)** be the least number of edges that must be added to G to get a triangle-free graph of diameter at most 2 (on the same vertex set). Let **H₂(n,d)** be the maximum of h₂(G) over all triangle-free graphs G with n vertices and maximum degree at most d. Problem 618 (Erdős, Gyárfás, Ruszinkó) asks whether H₂(n,d) = o(n²) when d = o(√n).

## 1. What was known and what is proved here

* Erdős, Gyárfás and Ruszinkó [EGR]: h₂(G) has order n log n if the maximum degree is bounded and there are no isolated vertices.
* Alon [A]: h₂(G) ≤ 2.5γn² if d ≤ γ√n and 2(log n)^{1/3}n^{−1/6} ≤ γ ≤ 1/10, for n sufficiently large. This answers Problem 618 with yes.
* Sadhu [S] (September 2026): H₂(n,d) = O(n(d²+1) log n) for every d; H₂(n,d) = O(nd log n log(d+1)) if d³ log n ≤ cn log(d+1); H₂(n,d) = O_ε(n^{3/2}(log n)^{1/2}) if d ≤ n^{1/2−ε}; H₂(n,d) ≤ (1/2+o(1))nd² if (n log n)^{1/3} ≪ d ≤ √n/10; and H₂(n,d) ≥ c nd/log d if d → ∞, d = o(√n). So H₂(n,n^β) = n^{1+β+o(1)} for 0 < β < 1/3, but for 1/3 ≤ β < 1/2 only 1+β ≤ exponent ≤ 3/2. The paper says (Remark 7.2): "The remaining gap is the interval 1/3 ≤ β < 1/2, where Corollary 1.12 gives exponents between 1 + β and 3/2."

**Theorem 1.** Let G be a triangle-free graph with n vertices and maximum degree at most d, where d ≥ 1 is an integer. Let L ≥ 1 be a real number with n ≥ 3.2·10⁷ d²L. Then

 h₂(G) ≤ 4600 n d L + 4n² exp(−√L/36).

**Corollary 1.** There are absolute constants c, C > 0 such that H₂(n,d) ≤ C n d (log n)² for all n ≥ 3 and 1 ≤ d ≤ c√n/log n.

**Corollary 2.** H₂(n,n^β) = n^{1+β+o(1)} for every fixed β with 0 < β < 1/2.

**Corollary 3.** There is an absolute constant c > 0 such that for every fixed γ ∈ (0,c] we have H₂(n,γ√n) ≤ (4e^{−c/γ}+o(1))n².

Corollary 2 closes the gap in [S]. Its lower bound is the one of [S]; the upper bound is Corollary 1. Corollary 3 replaces the bounds 2.5γn² of [A] and (1/2)γ²n² of [S] by an exponentially small multiple of n², which is better for very small γ only (the constants here are bad).

*Proof of the corollaries.* For Corollary 1 take L = (72 log n)²; then L ≥ 1 and 4n² exp(−√L/36) = 4. The condition on n holds if d ≤ c√n/log n with c small. Corollary 2: n^β ≤ c√n/log n for large n, and the lower bound is Corollary 6.1 of [S]. For Corollary 3 take d = ⌊γ√n⌋ and L = 1/(3.2·10⁷γ²), which does not depend on n; then ndL = O_γ(n^{3/2}) = o(n²) and √L/36 = c/γ with c = 1/(36·√(3.2·10⁷)); L ≥ 1 because γ ≤ c. ∎

**Relation to [S].** The proof has the same frame as the proof of Theorem 1.11 in [S]: a fixed triangle-free graph of diameter 2 serves as a template, the vertices of G get random labels in it, and a maximal conflict-free set of edges of the blow-up is added. There are two changes. (1) The template in [S] has maximum degree of order √m on m vertices and therefore about m^{3/2} edges. We use the graph of Füredi and Seress (Example 2.2 of their paper, as described in Example 2 of [AEHK]) and very unequal label probabilities: its q² points, an independent set, get at least 0.74 of the weight, so that the blow-up has only O(ndL) edges on average. (2) For a vertex x and a label i the expected number of neighbours of x in G with a label adjacent to i is at most d/q ≤ 1/1000, a bound that does not tend to 0, instead of n^{−ε+o(1)}; these neighbours compete for the same edges. We deal with this by proper colourings of the small components in which such conflicts happen. For Corollary 2 alone change (1) is enough: the proof in [S] then goes through with q about d·n^ε. So the exponent alone is a short combination of the proof in [S] with a known graph; what goes beyond that is the bound C n d (log n)² and the range up to c√n (Theorem 1, Corollaries 1 and 3).

## 2. The template

This graph is not new. It is Example 2 of Alon, Erdős, Holzman and Krivelevich [AEHK, Section 4] for k = 3, with one vertex in each class V_i, after exchanging the names of points and lines; they say that it coincides with Example 2.2 of Füredi and Seress [FS]. They also blow up the q² vertices that we call points, to get sparse maximal triangle-free graphs with given maximum degree. We describe it in our notation and prove the two properties we need.

Let q ≥ 3 be a prime power and take the affine plane of order q: q² points and q²+q lines, every point on q+1 lines, every line with q points, the lines in q+1 parallel classes of q lines each. Let R = R_q be the graph with the q² points and two copies ℓ₁, ℓ₂ of every line ℓ as vertices, and with the edges

* pℓ₁ and pℓ₂ for every point p on ℓ,
* ℓ₁m₂ for every two distinct parallel lines ℓ, m.

Points have degree 2(q+1), line vertices have degree q+(q−1) = 2q−1.

**Lemma 1.** R has no triangle, and any two distinct non-adjacent vertices have a common neighbour.

*Proof.* The points, the first copies and the second copies are three independent sets. So a triangle would be p, ℓ₁, m₂ with p on both ℓ and m, where ℓ and m are parallel and distinct; this is impossible.

Two points p ≠ p' have the common neighbour ℓ₁, where ℓ is the line through them. Let p be a point not on ℓ and let m be the parallel to ℓ through p; then m₂ is a common neighbour of p and ℓ₁, and m₁ is one of p and ℓ₂. Two line vertices of lines that meet have the common point as a common neighbour. The vertices ℓ₁ and ℓ₂ have every point of ℓ as a common neighbour. If ℓ, m are parallel and distinct, then ℓ₁m₂ is an edge, and ℓ₁, m₁ have the common neighbour k₂ for a third line k of the class; in the same way ℓ₂, m₂ have the common neighbour k₁. ∎

## 3. Setting for the proof of Theorem 1

Let q be the power of 2 with 1000d ≤ q < 2000d. Then 8q²L ≤ 3.2·10⁷d²L ≤ n. We give weights to the vertices ("labels") of R:

 π_ℓ = L/n for each of the 2(q²+q) line vertices, π_p = (1 − 2(q²+q)L/n)/q² for each of the q² points.

They sum to 1. Because of q²L/n ≤ 1/8 and q ≥ 1000 we have π_p ≥ 0.7/q² ≥ L/n, so that for every label k

 (1) L ≤ nπ_k, π_k ≤ 1/q².

For a label i let N(i) be its neighbourhood in R, and β_i = Σ_{j∈N(i)} π_j. Then

 (2) β_i ≤ 1/q for every label i.

For a point, β = 2(q+1)L/n ≤ 1/q since 2q(q+1)L ≤ n. For a line vertex, β = qπ_p+(q−1)L/n = 1/q − 2(q+1)L/n + (q−1)L/n < 1/q.

Give every vertex x of G a random label φ(x), independently, with P(φ(x) = k) = π_k. Let V_k = φ^{−1}(k) and U_i = ∪_{j∈N(i)} V_j. Let J be the graph on V(G) in which x and y are adjacent if φ(x) and φ(y) are adjacent in R. By Lemma 1, J has no triangle.

**The number of edges of J.** Twice the sum of π_iπ_j over the edges ij of R is the probability that a given pair is an edge of J. The edges between points and lines contribute 2(q+1)q²π_p L/n ≤ 2(q+1)L/n to this sum, and the q(q²−1) edges between lines contribute at most q³(L/n)² ≤ (q/8)L/n. Hence

 (3) E e(J) ≤ (n²/2) · 2 · (2q+2+q/8)L/n ≤ 2.2 q L n.

**Conflicts.** Write d_G for the distance in G. Let A be the set of edges xy of J with d_G(x,y) ≥ 3. Two edges of A are *in conflict* if they have a common end x, say they are xw and xw', and ww' ∈ E(G).

**Lemma 2.** Let I be a maximal conflict-free subset of A. Then G ∪ I has no triangle, and any two vertices x, y with adjacent labels have distance at most 2 in G ∪ I.

*Proof.* A triangle cannot have three edges in I ⊂ J. If two of its edges are in I, they are in conflict. If exactly one edge xy is in I, then d_G(x,y) ≤ 2. And G has no triangle. Now let φ(x), φ(y) be adjacent. If d_G(x,y) ≥ 3 and xy ∉ I, then by maximality xy is in conflict with an edge of I, say xz with yz ∈ E(G) (or yz with xz ∈ E(G)), and x, z, y is a path. ∎

**The random conflict-free set.** Put s = √L and r = ⌊2√s⌋+1. A triangle-free graph with N ≤ s vertices has a proper colouring with r colours: as long as some vertex has at least √N neighbours among the remaining vertices, give all these neighbours a new colour and delete them; this happens at most ⌊√N⌋ times. Afterwards the maximum degree is less than √N, and ⌈√N⌉ more colours are enough. In total ⌊√N⌋+⌈√N⌉ ≤ ⌊2√N⌋+1 colours.

Given φ, fix such a proper colouring of every component of G[U_i] with at least 2 and at most s vertices, for all labels i. Every vertex x of G, with label i = φ(x), chooses a random set Q_x ⊂ U_i as follows. For every component of G[U_i] with at least 2 and at most s vertices it chooses one of the r colours at random and takes the vertices of this colour; it takes all isolated vertices of G[U_i]; it takes nothing from the components with more than s vertices. All choices, for all x and all components, are independent. Each Q_x is an independent set of G. Let

 I₀ = {xy ∈ A : x ∈ Q_y and y ∈ Q_x}.

This set is conflict-free: if xw and xw' are in I₀, then w and w' are both in the independent set Q_x. Extend I₀ to a maximal conflict-free subset I of A and let H₁ = G ∪ I.

**Completion.** By Lemma 2, H₁ has no triangle. Now add edges one by one: as long as two vertices have distance at least 3 in the current graph, join them. This creates no triangle, and it ends with a triangle-free graph of diameter at most 2. The number of these last edges is at most the number of pairs at distance at least 3 in H₁. So

 (4) h₂(G) ≤ E e(J) + E #{ {x,y} : distance of x and y in H₁ is at least 3 }.

It remains to bound the last expectation.

## 4. Pairs at distance at least 3 in H₁

For any two labels i, j that are equal or not adjacent fix a common neighbour k = k(i,j) in R (Lemma 1; if i = j, any neighbour). If x and y have distance at least 3 in H₁, then d_G(x,y) ≥ 3, and i = φ(x), j = φ(y) are equal or not adjacent by Lemma 2. Put k = k(i,j). Then x, y ∈ U_k. We distinguish two cases.

**Components are small.** Fix a vertex x and a label k. Whatever the label of x is, the component K of x in G[U_k ∪ {x}] satisfies

 (5) P(|K| ≥ t+1) ≤ (e/1000)^t for every integer t ≥ 1.

To see this, explore K from x: take a discovered vertex that was not yet processed and test all its neighbours that were not tested before for membership in U_k. If |K| ≥ t+1, then the first t processed vertices lead to at least t successful tests. They have at most td tests, each successful with probability β_k ≤ 1/q independently of the others. So the probability is at most C(td,t) q^{−t} ≤ (ed/q)^t. The same holds if some vertices y are declared to be outside U_k.

**Case 1: x and y are in the same component of G[U_k].** For a given x the number of such y is at most the sum of |K|−1 over the at most 2(q+1) labels k ∈ N(φ(x)). By (5) each term has expectation at most Σ_{t≥1}(e/1000)^t < 0.003. So the expected number of pairs in Case 1 is less than 0.01qn.

**Case 2: x and y are in different components of G[U_k].** Fix x, y with d_G(x,y) ≥ 3, and fix their labels i, j, which are equal or not adjacent. The labels of all other vertices are still independent with the same distribution. We show that the probability of this case together with a distance of at least 3 in H₁ is at most 8 exp(−√L/36).

Write π = π_k and let B₂(x) be the set of vertices at distance at most 2 from x in G, including x. Let W be the set of all w ∈ V_k that are not in B₂(x) ∪ B₂(y) and have no neighbour (in G) in U_i ∪ U_j.

*Claim.* P(|W| < L/4) ≤ 5e^{−L/25}.

(i) The number of vertices other than x, y with label k is binomial with mean (n−2)π ≥ 0.99nπ, so by Chernoff's inequality it is less than (5/8)nπ with probability at most exp(−(0.36)²·0.99nπ/2) ≤ e^{−nπ/25}.

(ii) B₂(x) contains at most d² vertices other than x. The probability that at least nπ/16 of them, different from y, have label k is at most (16e d²/n)^{nπ/16} ≤ e^{−nπ/25}, because n ≥ 3.2·10⁷d². The same holds for y.

(iii) Let b be the number of vertices w outside B₂(x) ∪ B₂(y) with label k and with a neighbour in U_i. We claim P(b ≥ nπ/8) ≤ e^{−nπ/25}. Choose for each such w a neighbour z(w) ∈ U_i. All vertices w and z(w) are different from x and y. Colour all vertices red or blue at random; the expected number of w that are red with z(w) blue is b/4. So some colouring has at least b/4 such w. This gives a set T of vertices z and pairwise disjoint non-empty sets A_z ⊂ N_G(z) for z ∈ T, whose union is disjoint from T and has at least b/4 elements, such that all vertices of the sets A_z have label k and all z ∈ T are in U_i. For fixed T and (A_z), with a = Σ|A_z|, the probability of this is π^a β_i^{|T|}. Put y₀ = e². In the following sum T and the sets A_z run over vertices different from x and y only, because the labels of x and y are fixed and all w and z(w) are different from x and y. The probability that there is such a structure with a ≥ nπ/32 is at most

 y₀^{−nπ/32} Σ_{T,(A_z)} (πy₀)^a β_i^{|T|} ≤ y₀^{−nπ/32} ∏_{z}(1 + β_i((1+πy₀)^d − 1)) ≤ exp(−nπ/16 + nβ_i((1+πy₀)^d − 1)).

By (1), πy₀d ≤ e²d/q² < 1, so (1+πy₀)^d − 1 ≤ 2πy₀d, and with (2) the exponent is at most −nπ/16 + 2e²nπ d/q ≤ −nπ(0.0625−0.0148) < −nπ/25. The same holds for j in place of i.

If none of these events happens, then |W| ≥ nπ(5/8 − 2/16 − 2/8) = nπ/4 ≥ L/4. There are 5 events, and nπ ≥ L. This proves the claim.

*End of Case 2.* By (5), applied with y declared to be outside U_k, the probability that x and y are in different components of G[U_k] and that the component of x has more than s = √L vertices is at most (e/1000)^{⌊√L⌋} ≤ e^{−√L}. The same holds for y. Suppose now that |W| ≥ L/4 and that the components of x and y in G[U_k] are different and have at most s vertices. Let w ∈ W. Then xw, yw ∈ A, because k is adjacent to i and j and w ∉ B₂(x) ∪ B₂(y). We have w ∈ V_k ⊂ U_i, and w is an isolated vertex of G[U_i]. So w ∈ Q_x, and in the same way w ∈ Q_y. If x and y are both in Q_w, then xw and yw are in I₀ and x, y have distance at most 2 in H₁. Given φ, the event x, y ∈ Q_w has probability at least 1/r², since the components are different, and for different w ∈ W these events are independent. As r ≤ 3√s, i.e. r² ≤ 9√L, the probability that no w ∈ W works is at most

 (1−1/r²)^{L/4} ≤ exp(−L/(36√L)) = exp(−√L/36).

Altogether the probability in Case 2 is at most 5e^{−L/25} + 2e^{−√L} + e^{−√L/36} ≤ 8e^{−√L/36}, because L ≥ 1.

**Conclusion.** The expected number of pairs in Case 2 is at most (n²/2)·8e^{−√L/36}. By (3), (4) and Case 1

 h₂(G) ≤ 2.2qLn + 0.01qn + 4n²e^{−√L/36} ≤ 2.3qLn + 4n²e^{−√L/36} ≤ 4600 n d L + 4n²e^{−√L/36}. ∎

## 5. Limits

* Between the upper bound C n d (log n)² and the lower bound c n d/log d of [S] a power of log n remains. For fixed d ≥ 1 the order is n log n [EGR].
* We do not know the behaviour for d = γ√n with a fixed small γ > 0: the bound of Corollary 3 is a small multiple of n², and we have no lower bound of order n². For γ = (1+o(1))/√2 the incidence graph of a projective plane gives H₂(n,d) ≥ (1/4−o(1))n² for n = 2(q²+q+1), q a prime power ([A], [S]).
* The constants are not optimised.

## References

* [A] N. Alon, Triangle-free graphs of diameter 2, note on the author's page (Theorem 1.2); also Theorem 3.2 of Problems and results in Extremal Combinatorics – V.
* [AEHK] N. Alon, P. Erdős, R. Holzman, M. Krivelevich, On k-saturated graphs with restrictions on the degrees, J. Graph Theory 23 (1996), read in the version on the first author's page (Section 4, Example 2).
* [EGR] P. Erdős, A. Gyárfás, M. Ruszinkó, How to decrease the diameter of triangle-free graphs, Combinatorica 18 (1998), 493–501. Quoted from [S].
* [S] A. Sadhu, Completing triangle-free graphs to diameter two, 7 September 2026, doi:10.5281/zenodo.22650428.
* [FS] Z. Füredi, Á. Seress, Maximal triangle-free graphs with restrictions on the degrees, J. Graph Theory 18 (1994), 11–24, study the least number of edges of a maximal triangle-free graph with n vertices and maximum degree at most D. According to the abstract they know it up to a constant factor for D = cn^ε, 1/2 < ε < 1. We have not read the paper; Example 2.2 there is our template, according to [AEHK].
