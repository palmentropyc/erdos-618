# Notes for Erdős problem 618

## Sources opened

* A. Sadhu, Completing triangle-free graphs to diameter two, 7 September 2026, doi:10.5281/zenodo.22650428, 20 pages, read in full. Remark 7.2: "The remaining gap is the interval 1/3 ≤ β < 1/2, where Corollary 1.12 gives exponents between 1 + β and 3/2." The proof of the lower bound (Theorem 1.13, Corollary 6.1) was read and found correct; it uses the known graphs for R(3,k).
* N. Alon, Triangle-free graphs of diameter 2 (note on the author's page), read in full.
* The paper of Erdős, Gyárfás and Ruszinkó (Combinatorica 1998) was not opened; it is quoted from Sadhu's paper and from the pages of plasma-ai/erdos for 618 and 134.
* Füredi and Seress (J. Graph Theory 1994): only the abstract was seen. Sadhu cites this paper for a template with maximum degree of order √m, and says in Remark 7.3 that its bounds on the number of edges do not apply. Used as a template with larger maximum degree they do apply; that is the starting point of this note. Our template is Example 2.2 of this paper, according to [AEHK].
* [AEHK] N. Alon, P. Erdős, R. Holzman, M. Krivelevich, On k-saturated graphs with restrictions on the degrees, J. Graph Theory 23 (1996): abstract, introduction and Section 4 read, in the version on Alon's page, after the referee pointed to it. Example 2 for k = 3 ("which for k = 3 coincides with Example 2.2 of [5]", [5] being Füredi and Seress) is our graph R_q with points and lines exchanged. We had built the graph without knowing this source.

## Searches (28 December 2026) and what they returned

* GitHub, "erdos 618", "Erdos618", "Erdos134": formal statements and Lean versions of Alon's theorem (google-deepmind/formal-conjectures, plby/lean-proofs, Jayyhk/erdos-lean, rjwalters/lean-genius, ryantuck/erdos-ai, Siddhartha-Mahajan/lollipop-problem-formalization), graph-theory-AI/graph-theory-rocq (statements of 134 and 618), Drag0ndddd1118/jsp-000139-formalization and Robert1w0n5u3u4u51g/jsp618-lean (Lean versions of Alon's theorem; the second was found by the referee). Nothing on the size of h₂ beyond Alon.
* GitHub repositories by name: "completing triangle-free graphs diameter two", "triangle-free diameter 2 edges added", "Erdos Gyarfas diameter triangle-free", "maximal triangle-free graph maximum degree edges", "diameter triangle-free graphs edges added", "maximal triangle-free completion": nothing. The script used for this sent exact phrases; the referee repeated the searches with separate words and found only Lean versions of Alon's theorem.
* plasma-ai/erdos, pages 134 and 618: Alon's theorem and the case of bounded degree; Sadhu's paper is not mentioned.
* DataCite (Zenodo and arXiv), about 20 queries, among them "decrease the diameter of triangle-free graphs", "adding edges triangle-free graph diameter 2", "maximal triangle-free graph containing given graph few edges", "maximal triangle-free supergraph", "triangle-free diameter two completion number of edges", "Erdős Gyárfás Ruszinkó diameter", "completing graphs to maximal triangle-free graphs", "random blow-up template triangle-free diameter": only Sadhu's paper. The other records of the same author (about 40 titles up to 27 December) contain no continuation.
* DataCite records titled "618": nothing. OpenAlex refused all requests (HTTP 429).
* Four web searches (Alon, Sadhu, Füredi, Seress, "n^{1+β}", 134, 618, hexagonmath, luminaryoddities): Alon's note, arXiv:2406.00246 and hexagonmath.org/2612.00594 (least maximum degree of a triangle-free graph of diameter 2; another question). Nothing on this gap.

## What follows quickly from known results

* The exponent alone (Corollary 2) follows from the proof of Theorem 1.11 in Sadhu's paper as soon as one replaces the template by the graph of Füredi and Seress with q about d·n^ε (the referee went through this). We found no place where this was done. The note claims more: the bound C n d (log n)², and the bound for d up to a small constant times √n.
* Sadhu's general bound O(n(d²+1) log n) is better than nothing only up to d = √n/(log n)^{1/2}; for d ≥ n^{1/3} it is larger than ours by a power of n.

## Weakest points

* No human mathematician has checked the proof. Read first: (iii) in Section 4 (upper bound for the number of vertices with a conflict) and the end of Case 2 (which choices are independent of which).
* The constants are bad: the theorem is better than the trivial bound only for n above 10¹¹, and the bound for d = γ√n beats Sadhu's bound γ²n²/2 only for γ below about 10⁻⁷.
* The condition d ≥ 1; for d = 0 a star gives h₂ = n−1.

## Failed attempts

* Hubs joined to maximal independent sets (as in Sadhu's Theorem 1.4) for d ≥ n^{1/3}: about d² log n hubs are needed, and G can have independent sets of size n/2, so the bound is not better than n d² log n.
* Removing one of the two factors log n: a vertex x can have up to about log n/log log n neighbours with labels adjacent to the same label k, and all vertices of the class V_k see the same conflict. We did not find a way around this.
* A lower bound of order n² for d = γ√n with small γ: we could not get it from disjoint projective planes, because pairs in one plane can use common neighbours outside.

## Review before publication

A separate run of the same model rederived every step and constant of the theorem and the corollaries, built the whole construction with programs of its own for q = 5, 7, 8 on twelve graphs, and found no error in them. It is not a human review. Changes made after it:

* The template was presented as ours. It is known: Füredi and Seress, Example 2.2, restated as Example 2 of Alon, Erdős, Holzman and Krivelevich. All texts now say so, and they say that the exponent alone also follows from Sadhu's proof with this graph.
* A sentence in PROOF.md said that the template has very unequal degrees. That was false (the degrees are 2q+2 and 2q−1). The label probabilities are unequal.
* Smaller corrections of wording: diameter at most 2, "n large" in Alon's theorem, the weight of the points (at least 0.74), what the programs test, the range of the example of the projective plane.
* `run_all.sh` now compares the message of each control with the expected one.
