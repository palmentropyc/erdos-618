"""The probability estimates of Section 4.
1. (5) and the estimate in (iii), against exact probabilities on small graphs (all label patterns, fractions).
2. The numerical inequalities with q >= A d, A = 1000, L >= 1 and n >= 3.2 10^7 d^2 L.
Argument control-ratio: A = 10 instead of 1000; must be rejected."""
import itertools
import math
import random
import sys
from fractions import Fraction as F
from common import need, run

CONTROL = len(sys.argv) > 1 and sys.argv[1] == "control-ratio"
RATIO = 10 if CONTROL else 1000


def small_graph(rng, n, d):
    a = [set() for _ in range(n)]
    for _ in range(6 * n):
        x, y = rng.sample(range(n), 2)
        if len(a[x]) < d and len(a[y]) < d:
            a[x].add(y)
            a[y].add(x)
    return a


def component_size(a, x, inside):
    seen, todo = {x}, [x]
    while todo:
        for z in a[todo.pop()]:
            if z in inside and z not in seen:
                seen.add(z)
                todo.append(z)
    return len(seen)


def exact_components(rng):
    for d in (2, 3, 4):
        for _ in range(4):
            n = 10
            a = small_graph(rng, n, d)
            for p in (F(1, 20), F(1, 6), F(1, 3)):
                prob = [F(0)] * (n + 1)
                for mask in range(1 << (n - 1)):
                    inside = {v + 1 for v in range(n - 1) if mask >> v & 1}
                    prob[component_size(a, 0, inside)] += p ** len(inside) * (1 - p) ** (n - 1 - len(inside))
                need(sum(prob) == 1, "probabilities")
                for t in range(1, n):
                    need(sum(prob[t + 1:]) <= math.comb(t * d, t) * p ** t, "exact probability above the bound in (5)")


def exact_conflicts(rng):
    """Labels: k (then also in U_i), in U_i but not k, other. b = number of w with label k and a neighbour in U_i."""
    tight = 0.0
    for d in (1, 2, 3):
        for _ in range(3):
            n = 8
            a = small_graph(rng, n, d)
            for pi, beta in ((F(1, 50), F(1, 10)), (F(1, 20), F(1, 20)), (F(1, 200), F(1, 5))):
                prob = [F(0)] * (n + 1)
                for lab in itertools.product((0, 1, 2), repeat=n):
                    b = sum(1 for w in range(n) if lab[w] == 0 and any(lab[z] < 2 for z in a[w]))
                    prob[b] += pi ** lab.count(0) * (beta - pi) ** lab.count(1) * (1 - beta) ** lab.count(2)
                need(sum(prob) == 1, "probabilities")
                for b in range(1, n + 1):
                    exact = float(sum(prob[b:]))
                    m = -(-b // 4)
                    bound = min(y ** -m * (1 + float(beta) * ((1 + float(pi) * y) ** d - 1)) ** n for y in (1, 2, 4, 8, 16, 32, 64))
                    need(exact <= bound * (1 + 1e-12), "exact probability above the bound in (iii)")
                    tight = max(tight, exact / bound)
    print(f"largest quotient exact/bound in (iii): {tight:.3f}")


def numbers():
    e = math.e
    need(sum((e / RATIO) ** t for t in range(1, 60)) < 0.003, "Case 1: sum of (e/A)^t")
    need(4.4 * 0.003 < 0.02 and 2.0021 * 0.003 < 0.01, "Case 1: number of pairs")
    need(0.99 * (1 - 0.36) >= 5 / 8 and 0.36 ** 2 * 0.99 / 2 >= 1 / 25, "(i)")
    need(-math.log(16 * e / 3.2e7) / 16 >= 1 / 25, "(ii)")
    for d in (1, 2, 5, 100, 10 ** 6):
        for q in (RATIO * d, 2 * RATIO * d):
            for frac in (1, 0.5, 0.01, 1e-6):
                pi = frac / q ** 2
                u = pi * e ** 2
                need(u * d < 1 and math.expm1(d * math.log1p(u)) <= 2 * u * d, "(1+u)^d - 1 <= 2ud")
                need(1 / 16 - math.expm1(d * math.log1p(u)) / (q * pi) >= 1 / 25, "(iii)")
    x = 1.0
    while x < 1e6:                                    # x = sqrt(L)
        need(math.floor(x) * math.log(RATIO / e) >= x, "(e/A)^floor(sqrt L)")
        r = math.floor(2 * math.sqrt(x)) + 1
        need(r * r <= 9 * x * (1 + 1e-12), "r^2 <= 9 sqrt(L)")
        total = 5 * math.exp(-x * x / 25) + 2 * math.exp(-x) + math.exp(-x / 36)
        need(total <= 8 * math.exp(-x / 36), "sum of the probabilities")
        x *= 1.0007
    for n in range(1, 3000):
        root = math.isqrt(n)
        need(root + root + (root * root < n) <= math.isqrt(4 * n) + 1, "number of colours")
    need(8 * 4 * RATIO ** 2 <= 3.2e7 and 2.3 * 2 * RATIO <= 4600, "constants of Theorem 1")


def main():
    rng = random.Random(85)
    exact_components(rng)
    exact_conflicts(rng)
    numbers()
    print("OK check_inequalities")


run(main)
