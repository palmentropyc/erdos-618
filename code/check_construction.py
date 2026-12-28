"""The construction of Sections 3 and 4 on concrete graphs with small parameters (q between 4 and 11, far below 1000 d).
Everything that holds for every outcome is checked: I_0 is conflict-free, G + I has no triangle, two vertices with adjacent labels
have distance at most 2, a vertex w as in "End of Case 2" gives a common neighbour, the completed graph has no triangle and
diameter 2. The numbers of added edges are printed; they are examples, not evidence for the constants.
Argument control-conflict: conflicts are ignored; there must be a triangle."""
import random
import sys
from common import need, run, bits, add, edges, find_triangle, ball2, template

CONTROL = len(sys.argv) > 1 and sys.argv[1] == "control-conflict"


def copies(base, n):
    """Disjoint copies of a base graph (list of edges on 0..k-1) on n vertices, the rest isolated."""
    k = 1 + max(max(e) for e in base)
    g = [0] * n
    for c in range(n // k):
        for x, y in base:
            add(g, c * k + x, c * k + y)
    return g


def random_sparse(rng, n, d):
    g = [0] * n
    for _ in range(4 * n * d):
        x, y = rng.randrange(n), rng.randrange(n)
        if x != y and not g[x] & g[y] and max(bin(g[x]).count("1"), bin(g[y]).count("1")) < d:
            add(g, x, y)
    return g


def components(g, inside):
    left = inside
    while left:
        comp = left & -left
        new = comp
        while new:
            nb = 0
            for v in bits(new):
                nb |= g[v]
            new = nb & inside & ~comp
            comp |= new
        left &= ~comp
        yield comp


def colouring(g, comp):
    """Proper colouring as in Section 3; returns the list of colour classes."""
    size, left, classes = bin(comp).count("1"), comp, []
    again = True
    while again:
        again = False
        for v in bits(left):
            nb = g[v] & left
            if bin(nb).count("1") ** 2 >= size:
                classes.append(nb)
                left &= ~nb
                again = True
                break
    rest = []
    for v in bits(left):
        for i in range(len(rest)):
            if not rest[i] & g[v]:
                rest[i] |= 1 << v
                break
        else:
            rest.append(1 << v)
    classes += rest
    need(len(classes) <= int((4 * size) ** 0.5 + 1e-9) + 1, "too many colours")
    need(all(not g[v] & c for c in classes for v in bits(c)), "colouring not proper")
    return classes


def experiment(rng, name, g, q, L, s):
    n = len(g)
    R, np, nl = template(q)
    d = max(bin(a).count("1") for a in g)
    need(8 * q * q * L <= n, "n too small for q and L")
    need(find_triangle(g) is None, "G has a triangle")
    weights = [(1 - 2 * nl * L / n) / np] * np + [L / n] * (2 * nl)
    phi = rng.choices(range(len(R)), weights, k=n)
    V = [0] * len(R)
    for x in range(n):
        V[phi[x]] |= 1 << x
    U = [0] * len(R)
    for i in range(len(R)):
        for j in bits(R[i]):
            U[i] |= V[j]
    r = int((4 * s) ** 0.5 + 1e-9) + 1
    single, small, where = [0] * len(R), [[] for _ in R], [{} for _ in R]
    for i in range(len(R)):
        for comp in components(g, U[i]):
            for v in bits(comp):
                where[i][v] = comp
            if comp & (comp - 1) == 0:
                single[i] |= comp
            elif bin(comp).count("1") <= s:
                small[i].append(colouring(g, comp))
    Q = []
    for x in range(n):
        i = phi[x]
        c = single[i]
        for classes in small[i]:
            a = rng.randrange(r)
            if a < len(classes):
                c |= classes[a]
        Q.append(c)
    B = [ball2(g, x) for x in range(n)]
    A = [U[phi[x]] & ~B[x] for x in range(n)]
    I = [0] * n
    for x in range(n):
        for y in bits(A[x] & Q[x]):
            if Q[y] >> x & 1:
                I[x] |= 1 << y
    if CONTROL:
        I = list(A)
    else:
        need(all(not I[x] & g[w] for x in range(n) for w in bits(I[x])), "I_0 has a conflict")
    pairs = [(x, y) for x in range(n) for y in bits(A[x]) if x < y and not I[x] >> y & 1]
    rng.shuffle(pairs)
    for x, y in pairs:                                # extend I_0 to a maximal conflict-free set
        if not I[x] & g[y] and not I[y] & g[x]:
            add(I, x, y)
    H = [g[x] | I[x] for x in range(n)]
    need(find_triangle(H) is None, f"{name}: triangle in G + I")
    k_of, far, case1 = {}, [], 0
    full = (1 << n) - 1
    for x in range(n):
        close = ball2(H, x)
        need(not U[phi[x]] & ~close, "adjacent labels, but distance > 2")
        for y in bits(~close & full):
            if y > x:
                far.append((x, y))
                key = tuple(sorted((phi[x], phi[y])))
                if key not in k_of:
                    k_of[key] = next(bits(R[key[0]] & R[key[1]]))
                k = k_of[key]
                if where[k][x] == where[k][y]:
                    case1 += 1
                good = V[k] & ~B[x] & ~B[y] & single[phi[x]] & single[phi[y]]
                need(not any(Q[w] >> x & 1 and Q[w] >> y & 1 for w in bits(good)), "a good w did not give a common neighbour")
    added = edges(I)
    rng.shuffle(far)
    last = 0
    for x, y in far:
        if not H[x] & H[y] and not H[x] >> y & 1:
            add(H, x, y)
            last += 1
    need(find_triangle(H) is None, "triangle at the end")
    need(all(ball2(H, x) == full for x in range(n)), "diameter > 2 at the end")
    need(all(g[x] & ~H[x] == 0 for x in range(n)), "an edge of G is missing")
    need(edges(H) == edges(g) + added + last, "edge count")
    print(f"{name}: n={n} d={d} q={q} L={L}: |I|={added}, pairs left {len(far)} (Case 1: {case1}), last edges {last}, "
          f"added/(n^2/4) = {4 * (added + last) / n ** 2:.3f}")


def main():
    rng = random.Random(618)
    heawood = [(i, 7 + (i + a) % 7) for i in range(7) for a in (0, 1, 3)]
    petersen = [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)]
    k33 = [(i, 3 + j) for i in range(3) for j in range(3)]
    n = 1600
    experiment(rng, "matching", copies([(0, 1)], n), 4, 12, 4)
    experiment(rng, "paths of length 2", copies([(0, 1), (1, 2)], n), 5, 8, 4)
    experiment(rng, "Heawood graphs", copies(heawood, n), 7, 4, 6)
    experiment(rng, "Petersen graphs", copies(petersen, n), 5, 8, 6)
    experiment(rng, "K_{3,3}", copies(k33, n), 5, 8, 6)
    experiment(rng, "random, d = 4", random_sparse(rng, n, 4), 8, 3, 6)
    experiment(rng, "random, d = 8", random_sparse(rng, n, 8), 11, 1.6, 8)
    print("OK check_construction")


run(main)
