"""Section 2 and the weights of Section 3. Lemma 1 for q = 3, 4, 5, 7, 8, 11 by looking at all pairs; degrees; and for the weights:
sum 1, (1), (2), the formula and the bound (3), with fractions, for q = 1024, ..., 2^20 and n = 8 q^2 L.
Argument control-copies: the two copies of every line are joined as well; there must be a triangle."""
import sys
from fractions import Fraction as F
from common import need, run, template, find_triangle, ball2

CONTROL = len(sys.argv) > 1 and sys.argv[1] == "control-copies"


def main():
    for q in (3, 4, 5, 7, 8, 11):
        g, np, nl = template(q, CONTROL)
        need(np == q * q and nl == q * q + q, "numbers of points and lines")
        t = find_triangle(g)
        need(t is None, f"q = {q}: triangle in the template")
        full = (1 << len(g)) - 1
        for x in range(len(g)):
            need(ball2(g, x) == full, f"q = {q}: a pair at distance > 2")
            need(bin(g[x]).count("1") == (2 * q + 2 if x < np else 2 * q - 1), "degree")
        # weights on this small graph with n = 8 q^2 L, L = 1: beta_i and the edge sum, directly from the graph
        n, L = 8 * q * q, 1
        w = [(1 - F(2 * nl * L, n)) / np] * np + [F(L, n)] * (2 * nl)
        need(sum(w) == 1, "weights do not sum to 1")
        beta = [sum(w[j] for j in range(len(g)) if g[i] >> j & 1) for i in range(len(g))]
        need(beta[0] == F(2 * (q + 1) * L, n), "beta of a point")
        need(beta[-1] == F(1, q) - F(2 * (q + 1) * L, n) + F((q - 1) * L, n), "beta of a line vertex")
        total = sum(w[i] * beta[i] for i in range(len(g))) / 2
        need(total == 2 * (q + 1) * np * w[0] * F(L, n) + q * (q * q - 1) * F(L, n) ** 2, "edge sum")
    for e in range(10, 21):
        q = 2 ** e
        for L in (1, 7, 10 ** 6):
            for n in (8 * q * q * L, 100 * q * q * L):
                pl = F(L, n)
                pp = (1 - 2 * (q * q + q) * pl) / (q * q)
                need(pp >= F(7, 10) / (q * q) and pp >= pl and max(pp, pl) <= F(1, q * q), "(1)")
                need(2 * (q + 1) * pl <= F(1, q) and q * pp + (q - 1) * pl < F(1, q), "(2)")
                total = 2 * (q + 1) * q * q * pp * pl + q * (q * q - 1) * pl ** 2
                need(total <= F(22, 10) * q * pl, "(3)")
    print("OK check_template")


run(main)
