import os
from _json import make_scanner
from operator import itemgetter


class _ScannerContext:
    object_hook = None
    object_pairs_hook = None
    parse_float = float
    parse_int = int
    parse_constant = int
    strict = True
    memo = {}


_scan = make_scanner(_ScannerContext())
_SEPARATORS = {32: 44, 10: 44}  # space and newline become commas


def main():
    try:
        name = os.listdir("/input")[0]
        in_path = "/input/" + name
        out_path = "/output/" + name[:-2] + "out"
    except Exception:
        # Local runs only: python3 main.py <input> <output>
        import sys

        in_path = sys.argv[1]
        out_path = sys.argv[2]

    with open(in_path, "rb") as f:
        data = f.read()

    # The input is plain decimal integers separated by single spaces and
    # newlines, with a trailing newline. Turning the separators into commas
    # and wrapping in brackets yields a JSON array of exactly those integers
    # (plus one trailing 0 for the final separator), which the standard
    # library's C JSON scanner parses far faster than split() + int().
    # Weights stay exact Python integers throughout.
    try:
        a = _scan("[" + data.decode("ascii").translate(_SEPARATORS) + "0]", 0)[0]
    except Exception:
        a = list(map(int, data.split()))

    n = a[0]
    if n == 1:
        answer = 0
    elif a[1] < n - 1:
        answer = -1
    else:
        it = iter(a)
        next(it)
        next(it)
        edges = list(zip(it, it, it))  # (u, v, w) triples
        edges.sort(key=itemgetter(2))

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for u, v, w in edges:
            if parent[u] == parent[v]:
                # Same parent (this also covers loops u == v): already in
                # one component, so this edge can never join the tree.
                continue
            ru = parent[u]
            while parent[ru] != ru:
                ru = parent[ru]
            rv = parent[v]
            while parent[rv] != rv:
                rv = parent[rv]
            if ru == rv:
                parent[u] = ru
                parent[v] = ru
                continue
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            parent[u] = ru
            parent[v] = ru
            total += w
            taken += 1
            if taken == need:
                break
        answer = total if taken == need else -1

    with open(out_path, "wb") as f:
        f.write(b"%d\n" % answer)


main()
