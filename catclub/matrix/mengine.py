"""mengine.py - shared helpers for verify_matrix.py (CATClub DILR, Matrix & Number-Grid Puzzles).

A grid is a tuple of rows; each row is a tuple of whole numbers. Cell (r, c) is row r, column c,
both counted from 0 in the code and from 1 in the sets. Standard library only.
"""
from itertools import permutations, product

CBD = "CBD"
REPORT = []


def check(setno, title, configs, questions, open_info, difficulty, desc=None):
    lines = [f"Set {setno} — {title}", f"  valid configurations: {len(configs)}"]
    if open_info: lines.append(f"  deliberately open: {open_info}")
    if desc: lines.append(f"  solution: {desc}")
    ok_all = len(configs) > 0
    for qi, (qt, opts) in enumerate(questions, 1):
        truth = []
        for o in opts:
            if o == CBD: truth.append(None); continue
            vals = [bool(o(c)) for c in configs]
            truth.append("T" if all(vals) else ("F" if not any(vals) else "varies"))
        always_ = [i for i, t in enumerate(truth) if t == "T"]
        cbd = [i for i, t in enumerate(truth) if t is None]
        if len(always_) == 1: ans = always_[0]
        elif len(always_) == 0 and len(cbd) == 1: ans = cbd[0]
        else: ans = None; ok_all = False
        letters = "abcd"; disp = ["CBD" if t is None else t for t in truth]
        lines.append(f"  Q{qi} ({qt}): {dict(zip(letters, disp))} -> answer ({letters[ans] if ans is not None else '??'})")
    lines.append(f"  difficulty (conservative): {difficulty}/10   status: {'PASS' if ok_all else 'FAIL'}")
    REPORT.append("\n".join(lines)); print("\n".join(lines)); print()


def implies(a, b): return (not a) or b
def always(f, configs): return all(f(c) for c in configs)
def possible(f, configs): return any(f(c) for c in configs)


# ---------- grid shape ----------
def rows(g): return [list(r) for r in g]
def cols(g): return [list(c) for c in zip(*g)]
def diag(g): return [g[i][i] for i in range(len(g))]
def antidiag(g): n = len(g); return [g[i][n - 1 - i] for i in range(n)]
def cells(g): return [(r, c) for r in range(len(g)) for c in range(len(g[0]))]
def values(g): return [v for row in g for v in row]


def neighbours(g, r, c):
    """Cells sharing a side with (r, c) - never diagonal ones."""
    out = []
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        rr, cc = r + dr, c + dc
        if 0 <= rr < len(g) and 0 <= cc < len(g[0]): out.append((rr, cc))
    return out


def adjacent_pairs(g):
    """Every unordered pair of cells sharing a side, each listed once."""
    return [((r, c), (rr, cc)) for (r, c) in cells(g) for (rr, cc) in neighbours(g, r, c) if (rr, cc) > (r, c)]


# ---------- enumerators ----------
def fillings(nr, nc, domain, fixed=None):
    """Every nr x nc grid whose free cells each take any value in domain; fixed = {(r, c): v}."""
    fixed = fixed or {}
    free = [(r, c) for r in range(nr) for c in range(nc) if (r, c) not in fixed]
    for vals in product(domain, repeat=len(free)):
        m = dict(fixed); m.update(zip(free, vals))
        yield tuple(tuple(m[(r, c)] for c in range(nc)) for r in range(nr))


def row_grids(nr, row_options):
    """Every grid built by choosing each row from row_options[r] (a list of tuples)."""
    for rs in product(*[row_options[r] for r in range(nr)]):
        yield tuple(rs)


def all_rows(nc, domain):
    """Every row of length nc over domain."""
    return [tuple(t) for t in product(domain, repeat=nc)]


def distinct_fillings(nr, nc, symbols):
    """Every nr x nc grid using each of the symbols at most once (len(symbols) >= nr*nc)."""
    for p in permutations(symbols, nr * nc):
        yield tuple(tuple(p[r * nc:(r + 1) * nc]) for r in range(nr))


def latin_squares(n, symbols=None):
    """Every n x n grid in which each symbol appears exactly once in every row and every column."""
    symbols = list(symbols if symbols is not None else range(1, n + 1))
    perms = list(permutations(symbols))
    out = []

    def go(sofar):
        if len(sofar) == n: out.append(tuple(sofar)); return
        for p in perms:
            if all(p[c] != row[c] for row in sofar for c in range(n)): go(sofar + [p])
    go([])
    return out


def visible(line):
    """How many entries of a line are seen from its start: an entry is seen if it is larger than every entry before it."""
    seen, top = 0, None
    for v in line:
        if top is None or v > top: seen += 1; top = v
    return seen


def show(g):
    return " / ".join(" ".join(str(v) for v in row) for row in g)


# ---------- self-test against known counts ----------
def _selftest():
    from math import comb
    assert len(latin_squares(3)) == 12                     # known: 12 Latin squares of order 3
    assert len(latin_squares(4)) == 576                    # known: 576 Latin squares of order 4
    magic = [g for g in distinct_fillings(3, 3, range(1, 10))
             if len({sum(x) for x in rows(g) + cols(g) + [diag(g), antidiag(g)]}) == 1]
    assert len(magic) == 8                                 # known: 8 magic squares on 1-9 (rotations/reflections)
    perm_mats = [g for g in fillings(3, 3, (0, 1)) if all(sum(x) == 1 for x in rows(g) + cols(g))]
    assert len(perm_mats) == 6                             # 3! permutation matrices
    assert sum(1 for _ in fillings(2, 3, (0, 1))) == 64    # 2^6 fillings
    assert sum(1 for _ in fillings(2, 2, range(1, 4), {(0, 0): 1})) == 27   # 3^3 with one cell fixed
    assert len(adjacent_pairs(((0,) * 3,) * 3)) == 12      # a 3x3 grid has 12 side-sharing pairs
    assert len(adjacent_pairs(((0,) * 4,) * 3)) == 17      # a 3x4 grid has 17
    assert sum(1 for p in permutations(range(1, 5)) if visible(p) == 1) == 6        # tallest first: 3!
    assert sum(1 for p in permutations(range(1, 5)) if visible(p) == 4) == 1        # strictly increasing only
    assert sum(1 for p in permutations(range(1, 5)) if visible(p) == 2) == 11       # Stirling c(4,2) = 11
    assert sum(1 for g in fillings(2, 2, range(1, 10)) if all(sum(x) == 10 for x in rows(g) + cols(g))) == 9
    assert sum(1 for r in all_rows(3, range(0, 10)) if sum(r) == 9) == comb(11, 2)  # stars and bars: 55
    assert len(list(row_grids(2, [[(1,), (2,)], [(3,), (4,), (5,)]]))) == 6
    assert sorted(neighbours(((0,) * 3,) * 3, 1, 1)) == [(0, 1), (1, 0), (1, 2), (2, 1)]
    assert len(neighbours(((0,) * 3,) * 3, 0, 0)) == 2
    return True


SELFTEST = _selftest()
