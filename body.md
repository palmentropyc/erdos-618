**Who answered what, and what is added.** For a triangle-free graph G let h₂(G) be the least number of edges one has to add to get a triangle-free graph of diameter at most 2. Problem 618 (Erdős, Gyárfás, Ruszinkó) asks whether h₂(G) = o(n²) if the maximum degree is o(√n). Alon answered this with yes. Sadhu (September 2026) studied the true size: with H₂(n,d) the maximum of h₂ over all triangle-free graphs with n vertices and maximum degree at most d, that paper proves H₂(n,n^β) = n^{1+β+o(1)} for 0 < β < 1/3 and names the interval 1/3 ≤ β < 1/2 as the remaining gap. This note closes the gap: the exponent is 1+β for all β < 1/2. The exponent alone also follows from Sadhu's proof with a known graph, due to Füredi and Seress, as template. What is new is the bound C n d (log n)² and the range up to c√n.

**Known.**
- Erdős, Gyárfás, Ruszinkó: order n log n for bounded degree, without isolated vertices.
- Alon: h₂(G) ≤ 2.5γn² if the maximum degree is at most γ√n, 2(log n)^{1/3}n^{−1/6} ≤ γ ≤ 1/10, n large.
- Sadhu (doi:10.5281/zenodo.22650428): H₂(n,d) = O(nd log n log(d+1)) if d³ log n ≤ cn log(d+1); n^{3/2+o(1)} as an upper bound for d ≤ n^{1/2−ε}; (1/2+o(1))nd² for (n log n)^{1/3} ≪ d ≤ √n/10; lower bound c nd/log d for d → ∞, d = o(√n).

**Result.**

Theorem. Let G be triangle-free with n vertices and maximum degree at most d ≥ 1, and let L ≥ 1 be real with n ≥ 3.2·10⁷ d²L. Then h₂(G) ≤ 4600 n d L + 4n² exp(−√L/36).

Consequences:
1. H₂(n,d) ≤ C n d (log n)² for 1 ≤ d ≤ c√n/log n, with absolute constants. With the lower bounds of Sadhu (d → ∞) and of Erdős, Gyárfás and Ruszinkó (d fixed) this is the right order up to a power of log n.
2. H₂(n,n^β) = n^{1+β+o(1)} for every fixed 0 < β < 1/2.
3. H₂(n,γ√n) ≤ (4e^{−c/γ}+o(1))n² for every fixed 0 < γ ≤ c, where c > 0 is an absolute constant. The earlier bounds were 2.5γn² and (1/2+o(1))γ²n². The new one is better only for very small γ.

**Method.** The frame is Sadhu's: the vertices of G get random labels in a fixed triangle-free graph of diameter 2 (the template), and a maximal set of edges of the blow-up is added that creates no triangle with G. The template there has about m^{3/2} edges on m vertices. We take a known graph, due to Füredi and Seress (1994; see Example 2 of Alon, Erdős, Holzman and Krivelevich, On k-saturated graphs with restrictions on the degrees, 1996): the points of an affine plane of order q (q between 1000d and 2000d) and two copies ℓ₁, ℓ₂ of every line ℓ; a point is joined to both copies of the lines through it, and ℓ₁ to m₂ if ℓ and m are parallel and different. This graph has no triangle and diameter 2, and the points are an independent set. So the points can get at least 0.74 of the weight, and the blow-up has O(ndL) edges on average. The price is that a vertex now competes for the same edges with up to d/q ≤ 1/1000 of its neighbours on average, a bound that does not tend to 0. These conflicts live in small components, and random colours of proper colourings of these components settle them.

**How to check.** PROOF.md is a complete proof by hand of the theorem; the lower bound used in consequence 2 is Corollary 6.1 of Sadhu's paper. `run_all.sh` (under 20 seconds, plain Python) checks the template for six values of q, runs the construction on seven concrete graphs with 1600 vertices (with small parameters, outside the range of the theorem) and tests the steps that hold for all outcomes (I₀ conflict-free, Lemma 2, the end of Case 2, the completed graph), and tests the estimates (5) and (iii) against exact values on small graphs and the other estimates numerically. Three wrong versions are controls and must be rejected. The programs do not prove the theorem.

**What is not ours.** The question, the function H₂ and the problem of its exponent; the lower bound; the method of random labels in a template with a maximal conflict-free set of edges; the template (Füredi and Seress 1994, Example 2.2, according to Alon, Erdős, Holzman and Krivelevich 1996, Section 4, Example 2; we read Section 4 of the second paper and only the abstract of the first).

**Status.** Partial result: a power of log n remains between the bounds, and the behaviour for d of order √n is open. Written by Claude Opus 5.6 in Claude Code at the request of Daniel Seijo. No human mathematician has checked it.
