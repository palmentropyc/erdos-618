"""Small helpers. Failures raise CheckError explicitly, so python -O changes nothing. Graphs are lists of integer bit sets."""
import sys


class CheckError(Exception):
    pass


def need(condition, text):
    if not condition:
        raise CheckError(text)


def run(main):
    try:
        main()
    except CheckError as error:
        print("FAILED:", error)
        sys.exit(1)


def bits(x):
    while x:
        b = x & -x
        yield b.bit_length() - 1
        x ^= b


def add(g, x, y):
    g[x] |= 1 << y
    g[y] |= 1 << x


def edges(g):
    return sum(a.bit_count() for a in g) // 2 if hasattr(int, "bit_count") else sum(bin(a).count("1") for a in g) // 2


def find_triangle(g):
    for x in range(len(g)):
        for y in bits(g[x] >> (x + 1)):
            if g[x] & g[x + 1 + y]:
                return x, x + 1 + y
    return None


def ball2(g, x):
    b = g[x] | 1 << x
    for y in bits(g[x]):
        b |= g[y]
    return b


def template(q, control=False):
    """The graph R_q of Section 2, q prime or 4 or 8. Vertices: points, first copies, second copies.
    Returns the graph, the number of points and the number of lines. With control, the two copies of a line are joined too."""
    if q in (4, 8):
        poly, size = {4: (7, 4), 8: (11, 8)}[q]

        def mul(a, b):
            r = 0
            while b:
                if b & 1:
                    r ^= a
                a <<= 1
                if a & size:
                    a ^= poly
                b >>= 1
            return r

        def plus(a, b):
            return a ^ b
    else:
        def mul(a, b):
            return a * b % q

        def plus(a, b):
            return (a + b) % q
    lines = [(a, [x * q + plus(mul(a, x), b) for x in range(q)]) for a in range(q) for b in range(q)]
    lines += [(q, [x * q + y for y in range(q)]) for x in range(q)]
    np, nl = q * q, len(lines)
    g = [0] * (np + 2 * nl)
    for i, (slope, pts) in enumerate(lines):
        for p in pts:
            add(g, p, np + i)
            add(g, p, np + nl + i)
        for j, (slope2, _) in enumerate(lines):
            if slope == slope2 and (i != j or control):
                add(g, np + i, np + nl + j)
    return g, np, nl
