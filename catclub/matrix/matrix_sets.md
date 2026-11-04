# CAT DILR — Matrix & Number-Grid Puzzles — 30 Sets (Medium)
Nov 4, 2026 · CATClub

## House style and verification rules

1. **Names** — real Indian names, no shared first letters within a set; a one-line scenario opens each set.
2. **Closure statement** — opens every set: the grid's size, every given entry, every clue, and every unknown entry with its exact range (for example "each a whole number from 1 to 9"). It ends with "Nothing else is decided." Nothing outside the statement exists.
3. **No unstated assumptions.** Rows are numbered 1, 2, 3, … from the top and columns 1, 2, 3, … from the left; "cell (2, 3)" is row 2, column 3. Every entry is a whole number in the stated range, and each set says whether entries may repeat. A row or column sum (or product) covers every entry in that line. "Main diagonal" runs from cell (1, 1) to the bottom-right corner; "anti-diagonal" runs from the top-right corner to the bottom-left. "Adjacent" and "neighbour" mean sharing a side, never only a corner. In a Latin square each symbol appears exactly once in every row and every column. A tower is "seen" from a side of the grid if it is taller than every tower in front of it on that line. A shaded-cell count says how many cells of the line are shaded, not which ones.
4. **Four questions per set**, each with exactly one correct option. "Cannot be determined" appears only where it is the answer or a live distractor.
5. **Open sets** are labelled "(open set)". Their questions ask only what holds in every valid grid, or what follows under a stated extra condition.
6. **Solutions** run in numbered steps with exactly one *Note:* per set, and end with the answers and the verified count.
7. **Verification.** A script fills every unknown cell with every value in its stated range (every placement, where each number is used once), keeps the grids that meet every clue, and marks an option correct only if it holds in all of them. Difficulty is rated conservatively; the 30 sets average exactly 5.00, with every set between 4 and 6. The full report and the scripts are in the verification section.

## Part 1 — Row and column sums with missing cells (Sets 1–8)

Each set gives a grid with some entries missing, together with the sums of some or all of its rows and columns and, in most sets, one extra clue: a product, a comparison, a diagonal sum or a rule that numbers do not repeat. A line with one missing entry gives that entry at once; the work is in finding such a line, and in handling the blanks that the sums alone leave free. The verifier fills every missing cell with every value in its stated range and keeps the grids that meet every clue.

### Set 1 — The 3 × 3 sum grid

Meera fills a 3 × 3 grid with whole numbers. Five entries are known: cell (1, 1) is 5, cell (2, 2) is 6, cell (2, 3) is 2, cell (3, 1) is 7 and cell (3, 2) is 1. Each of the other four cells — (1, 2), (1, 3), (2, 1) and (3, 3) — holds a whole number from 1 to 9, and a number may appear more than once in the grid. The rows sum to 16, 12 and 17 (top to bottom) and the columns sum to 16, 15 and 14 (left to right). Nothing else is decided.

**Q1.** What number is in cell (1, 3)? (a) 4 (b) 3 (c) 2 (d) Cannot be determined **Q2.** What is the sum of the main diagonal? (a) 20 (b) 18 (c) 21 (d) Cannot be determined **Q3.** How many of the nine cells hold an even number? (a) 3 (b) 5 (c) 6 (d) 4 **Q4.** Which statement is true? (a) Cell (2, 1) holds 5 (b) The largest number in the grid is in row 1 (c) No number appears twice in the grid (d) Column 2 has the largest column sum

**Solution**

**Step 1 — Find a line with one blank.** Row 1 has two blanks, but column 1 has only one: 5 + (2, 1) + 7 = 16, so cell (2, 1) is 4. *Note:* start with a line that has exactly one blank; each answer then turns another line into a one-blank line.

**Step 2 — Work around the grid.** Column 2: (1, 2) + 6 + 1 = 15, so (1, 2) is 8. Row 1: 5 + 8 + (1, 3) = 16, so (1, 3) is 3. Row 3: 7 + 1 + (3, 3) = 17, so (3, 3) is 9.

**Step 3 — Check the unused sums.** Row 2: 4 + 6 + 2 = 12 ✓; column 3: 3 + 2 + 9 = 14 ✓. The grid is 5 8 3 / 4 6 2 / 7 1 9.

**Step 4 — Answer.** 3 (Q1); 5 + 6 + 9 = 20 (Q2); the even entries are 8, 4, 6 and 2, so 4 (Q3); Q4: the grid uses each of 1 to 9 exactly once ✓; cell (2, 1) is 4, the 9 is in row 3, and column 1 (16) has the largest column sum.

**Answers:** Q1 (b) · Q2 (a) · Q3 (d) · Q4 (c) — *verified: 1 of the 6,561 ways to fill the four blank cells*

### Set 2 — Shelf counts

Ishaan counts the books on three shelves of his shop, by genre. Each shelf (top, middle, bottom) holds some Fiction, History, Poetry and Science books. Seven counts are known: top shelf — Fiction 3, History 5, Science 2; middle shelf — Fiction 6, Poetry 1; bottom shelf — History 4, Science 5. Each of the other five counts is a whole number from 0 to 9. The top shelf holds 14 books and the middle shelf 16 books. Across all three shelves there are 10 Fiction, 11 History, 13 Poetry and 14 Science books. Nothing else is decided.

**Q1.** How many Poetry books are on the bottom shelf? (a) 7 (b) 9 (c) 8 (d) Cannot be determined **Q2.** How many books are on the bottom shelf in all? (a) 17 (b) 18 (c) 16 (d) 19 **Q3.** How many Science books are on the middle shelf? (a) 6 (b) 8 (c) 5 (d) 7 **Q4.** Which statement is true? (a) The middle shelf holds more History books than Poetry books (b) The bottom shelf holds fewer books than the top shelf (c) Fiction has more books than any other genre (d) The top shelf holds more Poetry books than the bottom shelf

**Solution**

**Step 1 — The top shelf.** Its only unknown is Poetry: 14 − 3 − 5 − 2 = 4. *Note:* the bottom shelf's total is not given, but it is not needed as a clue — it follows from the genre totals: 10 + 11 + 13 + 14 = 48 books in all, so the bottom shelf holds 48 − 14 − 16 = 18.

**Step 2 — Genre totals.** Poetry: 4 + 1 + bottom = 13, so the bottom shelf has 8 Poetry books. Fiction: 3 + 6 + bottom = 10, so 1. History: 5 + middle + 4 = 11, so the middle shelf has 2.

**Step 3 — The middle shelf.** 6 + 2 + 1 + Science = 16, so Science is 7. Check the Science total: 2 + 7 + 5 = 14 ✓. Bottom shelf: 1 + 4 + 8 + 5 = 18 ✓.

**Step 4 — Answer.** 8 (Q1); 18 (Q2); 7 (Q3); Q4: the middle shelf has 2 History and 1 Poetry ✓; the bottom shelf (18) holds more than the top (14), Science (14) beats Fiction (10), and the top shelf has 4 Poetry books against the bottom's 8.

**Answers:** Q1 (c) · Q2 (b) · Q3 (d) · Q4 (a) — *verified: 1 of the 100,000 ways to fill the five unknown counts*

### Set 3 — The missing corner

Farhan's 3 × 3 grid has its four corner cells missing. The rest reads: row 1 — (1, 2) is 2; row 2 — 4, 7, 1; row 3 — (3, 2) is 5. Each corner holds a whole number from 1 to 9. The rows sum to 16, 12 and 9 (top to bottom) and the columns sum to 13, 14 and 10 (left to right). No number appears twice in the same row or in the same column. Nothing else is decided.

**Q1.** What number is in cell (1, 1)? (a) 6 (b) 8 (c) 7 (d) Cannot be determined **Q2.** What is the sum of the four corner cells? (a) 17 (b) 19 (c) 18 (d) 16 **Q3.** What number is in cell (3, 3)? (a) 3 (b) 1 (c) 2 (d) Cannot be determined **Q4.** Which statement is false? (a) The main diagonal sums to 18 (b) Cell (1, 3) holds an even number (c) Row 3 holds the numbers 1, 3 and 5 (d) Column 1 has a larger sum than column 2

**Solution**

**Step 1 — One free value.** Call the top-left corner a. Row 1: a + 2 + (1, 3) = 16, so (1, 3) = 14 − a. Column 1: a + 4 + (3, 1) = 13, so (3, 1) = 9 − a. Column 3: (14 − a) + 1 + (3, 3) = 10, so (3, 3) = a − 5. Row 3 then gives (9 − a) + 5 + (a − 5) = 9 for every a. *Note:* the four sums around the corners fix only three of the four corners; one value stays free until the no-repeat rule is used.

**Step 2 — The range.** Every corner is from 1 to 9: a − 5 ≥ 1 gives a ≥ 6, and 9 − a ≥ 1 gives a ≤ 8. So a is 6, 7 or 8.

**Step 3 — Test each case.** a = 7 makes (1, 3) = 7 as well, a repeat in row 1 — out. a = 6 makes (3, 3) = 1, a repeat with the 1 in column 3 — out. a = 8 gives 8 2 6 / 4 7 1 / 1 5 3, with no repeats in any row or column ✓.

**Step 4 — Answer.** 8 (Q1); 8 + 6 + 1 + 3 = 18 (Q2); 3 (Q3); Q4: column 1 sums to 13 and column 2 to 14, so (d) is false; the diagonal is 8 + 7 + 3 = 18, (1, 3) is 6, and row 3 is 1, 5, 3.

**Answers:** Q1 (b) · Q2 (c) · Q3 (a) · Q4 (d) — *verified: 1 of the 6,561 ways to fill the four corners*

### Set 4 — Two unknowns x and y

Gauri's 3 × 3 grid reads x, 3, y in row 1; 2y, x, 4 in row 2; and 5, y, x + 1 in row 3, where x and y are whole numbers from 1 to 10. Row 1 sums to 13. The product of the three entries in column 3 is 112. No entry in the grid is larger than 12. Nothing else is decided.

**Q1.** What is the value of x? (a) 3 (b) 4 (c) 6 (d) Cannot be determined **Q2.** What is the sum of row 2? (a) 18 (b) 21 (c) 16 (d) 17 **Q3.** What is the sum of column 1? (a) 22 (b) 19 (c) 17 (d) 20 **Q4.** Which statement is true? (a) The number 4 appears exactly twice in the grid (b) The largest entry in the grid is in column 2 (c) The main diagonal has the same sum as row 3 (d) Column 2 sums to 13

**Solution**

**Step 1 — The sum clue.** Row 1: x + 3 + y = 13, so x + y = 10.

**Step 2 — The product clue.** Column 3 holds y, 4 and x + 1, so 4y(x + 1) = 112, that is y(x + 1) = 28. With x = 10 − y this is y(11 − y) = 28, which gives y = 4 or y = 7. *Note:* a sum and a product together give a quadratic — expect two candidates and look for the clue that separates them.

**Step 3 — Separate the cases.** y = 7, x = 3 makes cell (2, 1) = 2y = 14, larger than 12 — out. y = 4, x = 6 gives 6 3 4 / 8 6 4 / 5 4 7, with every entry at most 12 ✓.

**Step 4 — Answer.** x = 6 (Q1); 8 + 6 + 4 = 18 (Q2); 6 + 8 + 5 = 19 (Q3); Q4: column 2 is 3 + 6 + 4 = 13 ✓; 4 appears three times, the largest entry 8 is in column 1, and the diagonal (19) differs from row 3 (16).

**Answers:** Q1 (c) · Q2 (a) · Q3 (b) · Q4 (d) — *verified: 1 of the 100 pairs (x, y)*

### Set 5 — A diagonal clue

Pooja places the digits 1 to 9 in a 3 × 3 grid, each digit exactly once. Row 1 sums to 6 and row 3 sums to 24. Column 1 sums to 17 and column 2 sums to 12. The main diagonal sums to 14. Nothing else is decided.

**Q1.** What number is in the centre cell? (a) 5 (b) 4 (c) 6 (d) Cannot be determined **Q2.** What number is in cell (3, 1)? (a) 8 (b) 7 (c) 9 (d) Cannot be determined **Q3.** What is the sum of column 3? (a) 16 (b) 15 (c) 17 (d) 14 **Q4.** Which statement is true? (a) Cell (1, 1) holds 3 (b) The anti-diagonal sums to 16 (c) Row 2 reads 6, 5, 4 (d) Cell (3, 3) holds 9

**Solution**

**Step 1 — The rows' digits.** Three different digits summing to 6 can only be 1, 2, 3; three summing to 24 can only be 7, 8, 9. So row 1 is {1, 2, 3}, row 3 is {7, 8, 9} and row 2 is {4, 5, 6}. *Note:* an extreme sum (the smallest or largest possible) fixes which digits a line holds, though not their order.

**Step 2 — Column 2.** Column 2 takes one digit from each row, and the smallest possible such sum is 1 + 4 + 7 = 12. So column 2 is 1, 4, 7 and the centre is 4.

**Step 3 — Column 1 and the diagonal.** Column 1 now takes one of {2, 3}, one of {5, 6} and one of {8, 9}, summing to 17: 3 + 6 + 8, 3 + 5 + 9 or 2 + 6 + 9. The diagonal needs (1, 1) + (3, 3) = 14 − 4 = 10, where (3, 3) is the digit of row 3 left over. For 3 + 6 + 8, (3, 3) = 9 and 3 + 9 = 12 — out. For 3 + 5 + 9, (3, 3) = 8 and 3 + 8 = 11 — out. For 2 + 6 + 9, (3, 3) = 8 and 2 + 8 = 10 ✓. The grid is 2 1 3 / 6 4 5 / 9 7 8.

**Step 4 — Answer.** 4 (Q1); 9 (Q2); 3 + 5 + 8 = 16 (Q3); Q4: the anti-diagonal is 3 + 4 + 9 = 16 ✓; cell (1, 1) is 2, row 2 is 6, 4, 5, and (3, 3) is 8.

**Answers:** Q1 (b) · Q2 (c) · Q3 (a) · Q4 (b) — *verified: 1 of the 362,880 placements of the digits*

### Set 6 — Totals only (open set)

Tenzin fills a 3 × 3 grid with whole numbers from 1 to 4. The centre cell is 4. The rows sum to 6, 9 and 6 (top to bottom) and every column sums to 7. Every row contains three different numbers; a number may repeat within a column. Nothing else is decided.

**Q1.** What is the sum of the four corner cells? (a) 8 (b) 10 (c) 9 (d) Cannot be determined **Q2.** What number is in cell (1, 1)? (a) 1 (b) 2 (c) 3 (d) Cannot be determined **Q3.** If the main diagonal sums to 7, what number is in cell (3, 1)? (a) 3 (b) 2 (c) 1 (d) Cannot be determined **Q4.** Which statement must be true? (a) Cell (3, 3) holds an odd number (b) The four cells that share a side with the centre sum to 8 (c) Row 2 reads 3, 4, 2 (d) Column 1 contains a 1

**Solution**

**Step 1 — The rows.** Rows 1 and 3 sum to 6 with three different numbers from 1 to 4: only 1, 2, 3 works. Row 2 has 4 in the centre and two other different numbers summing to 5 — not 1 and 4, since 4 is already used — so it reads 2 4 3 or 3 4 2.

**Step 2 — The columns.** Each column sums to 7, so its row 1 and row 3 entries sum to 7 minus its row 2 entry. With row 2 = 2 4 3 the column pairs are {2, 3}, {1, 2}, {1, 3}, and row 1 is 2 1 3 or 3 2 1, with row 3 the other one. With row 2 = 3 4 2 the pairs are {1, 3}, {1, 2}, {2, 3}, and row 1 is 1 2 3 or 3 1 2. Four grids survive: 1 2 3 / 3 4 2 / 3 1 2; 2 1 3 / 2 4 3 / 3 2 1; 3 1 2 / 3 4 2 / 1 2 3; 3 2 1 / 2 4 3 / 2 1 3.

**Step 3 — What is fixed.** Rows 1 and 3 plus columns 1 and 3 count each corner twice and the four side cells once: 6 + 6 + 7 + 7 = 26 = 2 × corners + sides. The whole grid is 21 = corners + sides + 4. Subtracting, corners − 4 = 5, so the corners sum to 9 and the side cells to 8 in every grid. *Note:* the set is open by design, and every question is answered on all four grids; the corner sum is fixed by the totals alone, whichever grid is the real one.

**Step 4 — Answer.** 9 (Q1); cell (1, 1) is 1, 2 or 3 — cannot be determined (Q2); the diagonal is 7 only in the first two grids, and both have 3 in cell (3, 1) (Q3); Q4: the side cells sum to 8 in every grid ✓; (3, 3) is 2 in the first grid, row 2 is 2 4 3 in two grids, and column 1 is 2, 2, 3 in the second grid.

**Answers:** Q1 (c) · Q2 (d) · Q3 (a) · Q4 (b) — *verified: 4 of the 65,536 ways to fill the eight outer cells*

### Set 7 — Seed trays

Nandini sows marigold, tulsi and chilli seeds in three trays, A, B and C. Every tray holds from 1 to 9 seeds of each kind. Tray A holds 5 tulsi seeds and tray C holds 7 chilli seeds. Trays A, B and C hold 15, 12 and 18 seeds in all. Across the three trays there are 14 marigold and 15 tulsi seeds. Tray B holds twice as many marigold seeds as tray A. In tray B, there are more marigold seeds than tulsi and chilli seeds together. Nothing else is decided.

**Q1.** How many marigold seeds are in tray A? (a) 2 (b) 3 (c) 1 (d) 4 **Q2.** How many chilli seeds are there across the three trays? (a) 16 (b) 15 (c) 17 (d) 18 **Q3.** How many tulsi seeds are in tray C? (a) 6 (b) 3 (c) 9 (d) Cannot be determined **Q4.** Which statement is true? (a) Tray A holds more chilli seeds than tray C (b) Tray B holds exactly 2 tulsi seeds (c) Every tray holds more marigold than tulsi seeds (d) Tray C holds fewer marigold seeds than either of the other trays

**Solution**

**Step 1 — Everything in terms of one count.** Let tray A hold a marigold seeds. Then tray B holds 2a and tray C holds 14 − 3a. Tray A's chilli is 15 − 5 − a = 10 − a. Tray C's tulsi is 18 − 7 − (14 − 3a) = 3a − 3. Tray B's tulsi is 15 − 5 − (3a − 3) = 13 − 3a, and its chilli is 12 − 2a − (13 − 3a) = a − 1.

**Step 2 — The ranges.** Tray C's marigold 14 − 3a ≥ 1 gives a ≤ 4; tray B's tulsi 13 − 3a ≤ 9 gives a ≥ 2. So a is 2, 3 or 4.

**Step 3 — The comparison.** In tray B, 2a > (13 − 3a) + (a − 1) = 12 − 2a, so 4a > 12 and a > 3. Hence a = 4: tray A 4, 5, 6; tray B 8, 1, 3; tray C 2, 9, 7. *Note:* the chilli total never needed a: all seeds total 15 + 12 + 18 = 45, so chilli = 45 − 14 − 15 = 16 in every case.

**Step 4 — Answer.** 4 (Q1); 16 (Q2); 9 (Q3); Q4: tray C's 2 marigold seeds are fewer than A's 4 and B's 8 ✓; tray A holds 6 chilli to C's 7, tray B holds 1 tulsi, and tray A holds 4 marigold to 5 tulsi.

**Answers:** Q1 (d) · Q2 (a) · Q3 (c) · Q4 (d) — *verified: 1 of the 4,782,969 ways to fill the seven unknown counts*

### Set 8 — Sums and one comparison

Rohan fills a 3 × 3 grid with whole numbers from 1 to 9; numbers may repeat. Cell (1, 3) is 4 and cell (3, 1) is 6. The rows sum to 14, 19 and 12 (top to bottom) and the columns sum to 17, 17 and 11 (left to right). The product of cells (1, 1) and (2, 3) is 6. The centre cell holds a larger number than every other cell. Nothing else is decided.

**Q1.** What number is in cell (1, 1)? (a) 2 (b) 4 (c) 3 (d) Cannot be determined **Q2.** What number is in the centre cell? (a) 7 (b) 8 (c) 6 (d) 9 **Q3.** What is the sum of the main diagonal? (a) 16 (b) 17 (c) 15 (d) 18 **Q4.** Which statement is false? (a) Cell (2, 1) holds a smaller number than cell (1, 2) (b) Cell (3, 2) holds 1 (c) The four corner cells sum to 18 (d) The three entries of row 1 are all different

**Solution**

**Step 1 — Two free values.** Call cell (1, 1) a and cell (3, 2) f. Row 1 gives (1, 2) = 10 − a; column 1 gives (2, 1) = 11 − a; row 3 gives (3, 3) = 6 − f; column 3 gives (2, 3) = 11 − 4 − (6 − f) = 1 + f; column 2 gives the centre = 17 − (10 − a) − f = 7 + a − f. Row 2 then holds automatically.

**Step 2 — The product.** a × (1 + f) = 6, so (a, 1 + f) is (1, 6), (2, 3), (3, 2) or (6, 1). a = 1 makes (2, 1) = 10, above 9 — out. 1 + f = 1 makes f = 0, below 1 — out. Two cases remain: a = 2, f = 2 and a = 3, f = 1.

**Step 3 — The comparison.** a = 2, f = 2 gives 2 8 4 / 9 7 3 / 6 2 4: the centre 7 is smaller than the 9 in cell (2, 1) — out. a = 3, f = 1 gives 3 7 4 / 8 9 2 / 6 1 5: the centre 9 is larger than every other cell ✓. *Note:* the sums leave two values free; the product cuts them to two cases and the comparison picks one — each clue of a different kind does part of the work.

**Step 4 — Answer.** 3 (Q1); 9 (Q2); 3 + 9 + 5 = 17 (Q3); Q4: cell (2, 1) is 8 and cell (1, 2) is 7, so (a) is false; (3, 2) is 1, the corners are 3 + 4 + 6 + 5 = 18, and row 1 reads 3, 7, 4.

**Answers:** Q1 (c) · Q2 (d) · Q3 (b) · Q4 (a) — *verified: 1 of the 4,782,969 ways to fill the seven open cells*
