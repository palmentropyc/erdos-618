# Erdős problem 618: adding edges to reach diameter 2 costs n^{1+β+o(1)} in the worst case for maximum degree n^β, for all β < 1/2

h₂(G) is the least number of edges that must be added to a triangle-free graph G to get a triangle-free graph of diameter at most 2. Erdős, Gyárfás and Ruszinkó asked whether h₂(G) = o(n²) if the maximum degree is o(√n); Alon proved this. Sadhu (2026) found the exponent of the maximum of h₂ for maximum degree n^β, 0 < β < 1/3, and left 1/3 ≤ β < 1/2 open.

**Result.** The maximum of h₂ over triangle-free graphs with n vertices and maximum degree at most d is at most C n d (log n)² for 1 ≤ d ≤ c√n/log n. With Sadhu's lower bound the exponent is 1+β for all 0 < β < 1/2. PROOF.md also has a bound for d up to a small constant times √n. The template graph in the proof is known (Füredi and Seress 1994; Alon, Erdős, Holzman and Krivelevich 1996), and the exponent alone also follows from Sadhu's proof with it.

* `PROOF.md`: statements, earlier work, complete proof by hand, limits.
* `code/check_template.py`: the template graph (all pairs, q = 3, 4, 5, 7, 8, 11) and its weights.
* `code/check_construction.py`: the whole construction on seven concrete graphs with 1600 vertices.
* `code/check_inequalities.py`: the probability estimates against exact values on small graphs, and the numerical inequalities.
* `run_all.sh`: runs everything and three controls that must be rejected (under 20 seconds, Python 3.9 or later, no packages).
* `NOTES.md`: sources, searches, doubts, failed attempts.

The programs test single steps. They do not prove the theorem, and the proof does not depend on them.

**Use of AI.** Claude Opus 5.6 in Claude Code wrote the proof, the programs and the text at the request of Daniel Seijo. No human mathematician has checked it.
