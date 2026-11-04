"""verify_matrix.py - brute-force verification of CAT DILR Matrix & Number-Grid Puzzles, 30 sets (Medium).

Run: python3 -I verify_matrix.py   (mengine.py must sit in the same folder; standard library only)
Each block enumerates every grid allowed by its set's closure statement, keeps the grids that meet
every clue, and checks every option of every question with check().
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mengine import *          # check, always, implies, possible, CBD, REPORT and the grid helpers

DIFF = {}


def E(g, r, c):
    """Entry in row r, column c, both counted from 1 as in the sets."""
    return g[r - 1][c - 1]


def sums_ok(g, rs=None, cs=None):
    """Row sums equal rs and column sums equal cs (None entries are not given)."""
    if rs and any(t is not None and sum(row) != t for row, t in zip(rows(g), rs)): return False
    if cs and any(t is not None and sum(col) != t for col, t in zip(cols(g), cs)): return False
    return True


def run(setno, title, configs, questions, open_info, difficulty, desc=None):
    DIFF[setno] = difficulty
    check(setno, title, configs, questions, open_info, difficulty, desc)


# =====================================================================================
# Part 1 - Row and column sums with missing cells (Sets 1-8)
# =====================================================================================

# ===== Set 1 - The 3 x 3 sum grid =====
# Frame: cells (1,2), (1,3), (2,1), (3,3) each any whole number 1-9 (9^4 = 6,561 grids); the other five cells as given.
C = [g for g in fillings(3, 3, range(1, 10), {(0, 0): 5, (1, 1): 6, (1, 2): 2, (2, 0): 7, (2, 1): 1})
     if sums_ok(g, [16, 12, 17], [16, 15, 14])]
run(1, "The 3 × 3 sum grid", C, [
    ("cell (1,3)", [lambda g, v=v: E(g, 1, 3) == v for v in (4, 3, 2)] + [CBD]),
    ("main diagonal", [lambda g: sum(diag(g)) == 20, lambda g: sum(diag(g)) == 18, lambda g: sum(diag(g)) == 21, CBD]),
    ("# even cells", [lambda g, v=v: sum(1 for x in values(g) if x % 2 == 0) == v for v in (3, 5, 6, 4)]),
    ("true one", [lambda g: E(g, 2, 1) == 5,
                  lambda g: max(values(g)) in g[0],
                  lambda g: len(set(values(g))) == 9,
                  lambda g: sum(cols(g)[1]) == max(sum(c) for c in cols(g))])],
    None, 4, "; ".join(show(g) for g in C))

# ===== Set 2 - Shelf counts =====
# Frame: shelves top/middle/bottom (rows) x Fiction, History, Poetry, Science (columns); the five blank
# cells (1,3), (2,2), (2,4), (3,1), (3,3) each any whole number 0-9 (10^5 = 100,000 tables).
C = [g for g in fillings(3, 4, range(0, 10), {(0, 0): 3, (0, 1): 5, (0, 3): 2, (1, 0): 6, (1, 2): 1, (2, 1): 4, (2, 3): 5})
     if sums_ok(g, [14, 16, None], [10, 11, 13, 14])]
run(2, "Shelf counts", C, [
    ("bottom poetry", [lambda g, v=v: E(g, 3, 3) == v for v in (7, 9, 8)] + [CBD]),
    ("bottom shelf total", [lambda g, v=v: sum(g[2]) == v for v in (17, 18, 16, 19)]),
    ("middle science", [lambda g, v=v: E(g, 2, 4) == v for v in (6, 8, 5, 7)]),
    ("true one", [lambda g: E(g, 2, 2) > E(g, 2, 3),
                  lambda g: sum(g[2]) < sum(g[0]),
                  lambda g: sum(cols(g)[0]) == max(sum(c) for c in cols(g)),
                  lambda g: E(g, 1, 3) > E(g, 3, 3)])],
    None, 4, "; ".join(show(g) for g in C))

# ===== Set 3 - The missing corner =====
# Frame: the four corner cells each any whole number 1-9 (9^4 = 6,561 grids); the edge and centre cells as given.
C = [g for g in fillings(3, 3, range(1, 10), {(0, 1): 2, (1, 0): 4, (1, 1): 7, (1, 2): 1, (2, 1): 5})
     if sums_ok(g, [16, 12, 9], [13, 14, 10]) and all(len(set(x)) == 3 for x in rows(g) + cols(g))]
run(3, "The missing corner", C, [
    ("cell (1,1)", [lambda g: E(g, 1, 1) == 6, lambda g: E(g, 1, 1) == 8, lambda g: E(g, 1, 1) == 7, CBD]),
    ("corner sum", [lambda g, v=v: E(g, 1, 1) + E(g, 1, 3) + E(g, 3, 1) + E(g, 3, 3) == v for v in (17, 19, 18, 16)]),
    ("cell (3,3)", [lambda g, v=v: E(g, 3, 3) == v for v in (3, 1, 2)] + [CBD]),
    ("false one", [lambda g: not (sum(diag(g)) == 18),
                   lambda g: not (E(g, 1, 3) % 2 == 0),
                   lambda g: not (sorted(g[2]) == [1, 3, 5]),
                   lambda g: not (sum(cols(g)[0]) > sum(cols(g)[1]))])],
    None, 5, "; ".join(show(g) for g in C))

# ===== Set 4 - Two unknowns x and y =====
# Frame: x and y each any whole number 1-10 (100 pairs); the grid is x 3 y / 2y x 4 / 5 y x+1.
def g4(x, y): return ((x, 3, y), (2 * y, x, 4), (5, y, x + 1))
C = [g4(x, y) for x in range(1, 11) for y in range(1, 11)
     if x + 3 + y == 13 and y * 4 * (x + 1) == 112 and max(values(g4(x, y))) <= 12]
run(4, "Two unknowns x and y", C, [
    ("x", [lambda g: E(g, 1, 1) == 3, lambda g: E(g, 1, 1) == 4, lambda g: E(g, 1, 1) == 6, CBD]),
    ("row 2 sum", [lambda g, v=v: sum(g[1]) == v for v in (18, 21, 16, 17)]),
    ("column 1 sum", [lambda g, v=v: sum(cols(g)[0]) == v for v in (22, 19, 17, 20)]),
    ("true one", [lambda g: values(g).count(4) == 2,
                  lambda g: max(values(g)) in cols(g)[1],
                  lambda g: sum(diag(g)) == sum(g[2]),
                  lambda g: sum(cols(g)[1]) == 13])],
    None, 5, "; ".join(f"x = {E(g, 1, 1)}, y = {E(g, 1, 3)}: " + show(g) for g in C))

# ===== Set 5 - A diagonal clue =====
# Frame: the digits 1-9 placed in the nine cells, each exactly once (9! = 362,880 grids).
C = [g for g in distinct_fillings(3, 3, range(1, 10))
     if sum(g[0]) == 6 and sum(g[2]) == 24 and sum(cols(g)[1]) == 12 and sum(cols(g)[0]) == 17 and sum(diag(g)) == 14]
run(5, "A diagonal clue", C, [
    ("centre", [lambda g: E(g, 2, 2) == 5, lambda g: E(g, 2, 2) == 4, lambda g: E(g, 2, 2) == 6, CBD]),
    ("cell (3,1)", [lambda g, v=v: E(g, 3, 1) == v for v in (8, 7, 9)] + [CBD]),
    ("column 3 sum", [lambda g, v=v: sum(cols(g)[2]) == v for v in (16, 15, 17, 14)]),
    ("true one", [lambda g: E(g, 1, 1) == 3,
                  lambda g: sum(antidiag(g)) == 16,
                  lambda g: g[1] == (6, 5, 4),
                  lambda g: E(g, 3, 3) == 9])],
    None, 5, "; ".join(show(g) for g in C))

# ===== Set 6 - Totals only (open: four grids) =====
# Frame: the eight cells other than the centre each any whole number 1-4 (4^8 = 65,536 grids); the centre is 4.
C = [g for g in fillings(3, 3, range(1, 5), {(1, 1): 4})
     if sums_ok(g, [6, 9, 6], [7, 7, 7]) and all(len(set(r)) == 3 for r in rows(g))]
CT = [g for g in C if sum(diag(g)) == 7]                     # grids meeting Q3's condition
side = lambda g: E(g, 1, 2) + E(g, 2, 1) + E(g, 2, 3) + E(g, 3, 2)
run(6, "Totals only", C, [
    ("corner sum", [lambda g, v=v: E(g, 1, 1) + E(g, 1, 3) + E(g, 3, 1) + E(g, 3, 3) == v for v in (8, 10, 9)] + [CBD]),
    ("cell (1,1)", [lambda g, v=v: E(g, 1, 1) == v for v in (1, 2, 3)] + [CBD]),
    ("if diagonal 7: cell (3,1)", [lambda g, v=v: len(CT) > 0 and always(lambda h: E(h, 3, 1) == v, CT) for v in (3, 2, 1)] + [CBD]),
    ("must be true", [lambda g: E(g, 3, 3) % 2 == 1,
                      lambda g: side(g) == 8,
                      lambda g: g[1] == (3, 4, 2),
                      lambda g: 1 in cols(g)[0]])],
    "four grids by design (rows 1 and 3 are orders of 1, 2, 3; row 2 is 2 4 3 or 3 4 2)", 5,
    "; ".join(show(g) for g in C))

# ===== Set 7 - Seed trays =====
# Frame: trays A, B, C (rows) x marigold, tulsi, chilli (columns); every count any whole number 1-9.
# Rows are generated from all 9^3 = 729 rows and kept when they meet their tray total (each row is
# kept or dropped by that clue alone), then every combination of kept rows is tested.
R = all_rows(3, range(1, 10))
opts = [[r for r in R if sum(r) == t] for t in (15, 12, 18)]
C = [g for g in row_grids(3, opts)
     if E(g, 1, 2) == 5 and E(g, 3, 3) == 7 and sum(cols(g)[0]) == 14 and sum(cols(g)[1]) == 15
     and E(g, 2, 1) == 2 * E(g, 1, 1) and E(g, 2, 1) > E(g, 2, 2) + E(g, 2, 3)]
run(7, "Seed trays", C, [
    ("A marigold", [lambda g, v=v: E(g, 1, 1) == v for v in (2, 3, 1, 4)]),
    ("chilli total", [lambda g, v=v: sum(cols(g)[2]) == v for v in (16, 15, 17, 18)]),
    ("C tulsi", [lambda g, v=v: E(g, 3, 2) == v for v in (6, 3, 9)] + [CBD]),
    ("true one", [lambda g: E(g, 1, 3) > E(g, 3, 3),
                  lambda g: E(g, 2, 2) == 2,
                  lambda g: all(E(g, r, 1) > E(g, r, 2) for r in (1, 2, 3)),
                  lambda g: E(g, 3, 1) < min(E(g, 1, 1), E(g, 2, 1))])],
    None, 5, "; ".join(show(g) for g in C))

# ===== Set 8 - Sums and one comparison =====
# Frame: every cell any whole number 1-9 except (1,3) = 4 and (3,1) = 6. Rows are generated from all
# 9^3 = 729 rows and kept when they meet their row sum and given cell, then every combination is tested.
opts = [[r for r in R if sum(r) == 14 and r[2] == 4], [r for r in R if sum(r) == 19], [r for r in R if sum(r) == 12 and r[0] == 6]]
C = [g for g in row_grids(3, opts)
     if sums_ok(g, None, [17, 17, 11]) and E(g, 1, 1) * E(g, 2, 3) == 6
     and all(E(g, 2, 2) > v for (r, c), v in zip(cells(g), values(g)) if (r, c) != (1, 1))]
run(8, "Sums and one comparison", C, [
    ("cell (1,1)", [lambda g: E(g, 1, 1) == 2, lambda g: E(g, 1, 1) == 4, lambda g: E(g, 1, 1) == 3, CBD]),
    ("centre", [lambda g, v=v: E(g, 2, 2) == v for v in (7, 8, 6, 9)]),
    ("main diagonal", [lambda g, v=v: sum(diag(g)) == v for v in (16, 17, 15, 18)]),
    ("false one", [lambda g: not (E(g, 2, 1) < E(g, 1, 2)),
                   lambda g: not (E(g, 3, 2) == 1),
                   lambda g: not (E(g, 1, 1) + E(g, 1, 3) + E(g, 3, 1) + E(g, 3, 3) == 18),
                   lambda g: not (len(set(g[0])) == 3)])],
    None, 6, "; ".join(show(g) for g in C))


# =====================================================================================
# Summary
# =====================================================================================
if __name__ == "__main__":
    n_pass = sum(1 for block in REPORT if block.endswith("PASS"))
    total = sum(DIFF.values())
    print(f"Sets checked: {len(REPORT)}   PASS: {n_pass}   difficulty total: {total}   average: {total / len(DIFF):.2f}")
