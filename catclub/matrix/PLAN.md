# CAT DILR — Matrix & Number-Grid Puzzles — 30 Sets (Medium) — Plan

Topic 1 of the builder list. Ratings: six 4s, eighteen 5s, six 6s → 150 ÷ 30 = 5.00. Open sets: 6, 13, 19, 27, 29 (five).

## Parts

| Set | Working title | Sub-type | Rating | Open |
|---|---|---|---|---|
| **Part 1** | **Row and column sums with missing cells (Sets 1–8)** | | | |
| 1 | The 3 × 3 sum grid | sum grid | 4 | |
| 2 | Shelf counts | sum grid | 4 | |
| 3 | The missing corner | sum grid | 5 | |
| 4 | Two unknowns x and y | sum grid | 5 | |
| 5 | A diagonal clue | sum grid | 5 | |
| 6 | Totals only | sum grid | 5 | open |
| 7 | Seed trays | sum grid | 5 | |
| 8 | Sums and one comparison | sum grid | 6 | |
| **Part 2** | **Each digit once per row and column (Sets 9–15)** | | | |
| 9 | Four symbols, four rows | Latin square | 4 | |
| 10 | Coloured tiles | Latin square | 5 | |
| 11 | A square with a sum clue | Latin square | 5 | |
| 12 | Greater-than signs | Latin square | 5 | |
| 13 | The half-filled square | Latin square | 5 | open |
| 14 | Diagonals distinct too | Latin square | 6 | |
| 15 | The five-day rota | Latin square | 5 | |
| **Part 3** | **Product, parity and adjacency constraints (Sets 16–23)** | | | |
| 16 | Odd and even cells | cell constraints | 4 | |
| 17 | Row products | cell constraints | 4 | |
| 18 | Neighbours differ by more than 1 | cell constraints | 5 | |
| 19 | Consecutive numbers touch | cell constraints | 5 | open |
| 20 | Prime neighbours | cell constraints | 6 | |
| 21 | Column products and parity | cell constraints | 5 | |
| 22 | Sum of the neighbours | cell constraints | 5 | |
| 23 | The magic square with a twist | cell constraints | 6 | |
| **Part 4** | **Grids rebuilt from row and column clues (Sets 24–30)** | | | |
| 24 | Shaded cells from counts | rebuilt grid | 4 | |
| 25 | Lookout towers | rebuilt grid | 5 | |
| 26 | Largest and smallest in each row | rebuilt grid | 5 | |
| 27 | Two pictures, one set of counts | rebuilt grid | 6 | open |
| 28 | A grid of 0s, 1s and 2s | rebuilt grid | 5 | |
| 29 | Towers and sums | rebuilt grid | 5 | open |
| 30 | Four kinds of clue | rebuilt grid | 6 | |

Part totals: 39 + 35 + 40 + 36 = 150.

## Conventions (stated inside every set that needs them)

- Rows are numbered 1, 2, 3, … from the top and columns 1, 2, 3, … from the left; "cell (2, 3)" is row 2, column 3.
- Every entry is a whole number in a stated range; the set says whether 0 is allowed and whether entries may repeat.
- "Adjacent" or "neighbour" means sharing a side, never only a corner.
- A row or column sum (or product) is the sum (or product) of every entry in that line.
- "Diagonal" means the main diagonal from (1, 1) to the bottom-right corner unless the set names the other one.
- In a Latin square each symbol appears exactly once in every row and every column.
- A tower is "seen" from a side of the grid if it is taller than every tower in front of it on that line.
- A shaded-cell count gives how many cells of that line are shaded; nothing is said about where.

## Files

- `mengine.py` — shared helpers (`check`, `always`, `implies`, `possible`, `CBD`, `REPORT`, grid enumerators, `neighbours`, `visible`), self-tested on import against known counts (12 and 576 Latin squares, 8 magic squares, 6 permutation matrices, 12 and 17 side-sharing pairs, visibility counts 6/11/1, stars-and-bars 55).
- `verify_matrix.py` — one block per set (built part by part).
