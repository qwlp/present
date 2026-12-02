# CTEC2711 Group 1: Riverside Library (Completed Project Brief)

| Item | Details |
|---|---|
| Module | CTEC2711 Data Structures and Algorithms (CTEC2711C_2026_602) |
| Lecturer | Dr. Paul Morrison, DSc, MBA (paul.morrison@dmu.ac.uk) |
| Faculty | Faculty of Computing, De Montfort University Cambodia |
| Group | Group 1: Riverside Library |
| Records | Book: bookNumber (int), title (String), year (int) |
| Structures Built | Array, Binary Search Tree, Hash Map (Java, built from scratch) |
| Sorting Algorithms | Insertion Sort (simple) vs Merge Sort (faster) |

## Step 1: Understand Your Organisation

**Scenario:** Books. Each book has a book number, a title, and a year. Staff add books, remove lost books, and look up a book by its number.

| Staff Action | Description | Frequency |
|---|---|---|
| Add a book record | Staff register newly purchased or donated books into the library catalogue. | Regular |
| Remove a lost book | Staff delete lost or damaged books from the catalogue by book number. | Regular |
| Find a book by book number | Staff look up a book number when checking availability, loans, and returns. | **MOST COMMON (CIRCLED)** |
| Display all books in order | Staff list the full catalogue sorted by book number for shelf audits. | Regular |

**Most Common Action:** Find a book by its book number (happens constantly at the desk for loans, returns, and availability checks).

## Step 2: Chosen Data Structures and Prediction Table

| Structure | Predicted Add | Predicted Remove | Predicted Find |
|---|---|---|---|
| Array | O(1) at the end | O(n), later books must shift left | O(n) linear scan if unsorted |
| Binary Search Tree | O(log n) average; O(n) worst if sorted | O(log n) average; O(n) worst if skewed | O(log n) average; O(n) worst if skewed |
| Hash Map | O(1) average; O(n) worst on heavy collisions | O(1) average; O(n) worst on heavy collisions | O(1) average; O(n) worst on heavy collisions |

## Step 3 & Step 4: Custom Java Build and Ten-Record Tests

All Java files are located in `code/` with authors named at the top of each file and a one-sentence comment above each action:
- `code/Book.java`
- `code/BookArray.java`
- `code/BookBST.java`
- `code/BookHashMap.java`
- `code/Searching.java`
- `code/Sorting.java`
- `code/Main.java`

| Test Case (10 Fictional Records) | Expected Output | Actual Java Output | Status |
|---|---|---|---|
| Add 10 books (#101 to #110) | Size becomes 10 across Array, BST, and Hash Map | Size = 10 in all three structures | PASS |
| Display all 10 books | All 10 fictional books printed (BST prints sorted #101-#110) | All 10 books displayed accurately | PASS |
| Find existing book (#104) | Returns Book #104 | Modern Database Design (2021) | Book #104 | Modern Database Design (2021) | PASS |
| Find missing book (#999) | Returns null (not found) | null | PASS |
| Remove book (#104) & display | Returns true, size drops to 9, #104 no longer listed | true, size = 9, #104 removed | PASS |

## Step 5: Benchmark Timings (100, 1,000, and 10,000 Records, 3 Runs Each)

| Structure | Action | N | Run 1 (ms) | Run 2 (ms) | Run 3 (ms) | Average (ms) |
|---|---|---:|---:|---:|---:|---:|
| Array | Add all N | 100 | 0.0021 | 0.0018 | 0.0017 | **0.0019** |
| Array | Add all N | 1,000 | 0.0157 | 0.0157 | 0.0153 | **0.0156** |
| Array | Add all N | 10,000 | 0.1662 | 0.1346 | 0.1217 | **0.1408** |
| Array | Find x1,000 | 100 | 0.2146 | 0.1855 | 0.1736 | **0.1912** |
| Array | Find x1,000 | 1,000 | 1.5851 | 0.1733 | 0.1755 | **0.6446** |
| Array | Find x1,000 | 10,000 | 1.2439 | 1.2348 | 1.1291 | **1.2026** |
| Array | Remove x100 | 100 | 0.0764 | 0.0767 | 0.0169 | **0.0567** |
| Array | Remove x100 | 1,000 | 0.2499 | 0.2510 | 0.2535 | **0.2514** |
| Array | Remove x100 | 10,000 | 3.6600 | 0.7886 | 0.4038 | **1.6175** |
| Binary Search Tree | Add all N | 100 | 0.0072 | 0.0064 | 0.0061 | **0.0066** |
| Binary Search Tree | Add all N | 1,000 | 0.0895 | 0.0854 | 0.0591 | **0.0780** |
| Binary Search Tree | Add all N | 10,000 | 0.8832 | 0.8687 | 0.8352 | **0.8624** |
| Binary Search Tree | Find x1,000 | 100 | 0.0548 | 0.0516 | 0.0560 | **0.0541** |
| Binary Search Tree | Find x1,000 | 1,000 | 0.0837 | 0.0830 | 0.0811 | **0.0826** |
| Binary Search Tree | Find x1,000 | 10,000 | 0.1155 | 0.1124 | 0.1177 | **0.1152** |
| Binary Search Tree | Remove x100 | 100 | 0.0228 | 0.0184 | 0.0237 | **0.0216** |
| Binary Search Tree | Remove x100 | 1,000 | 0.0114 | 0.0108 | 0.0110 | **0.0111** |
| Binary Search Tree | Remove x100 | 10,000 | 0.0154 | 0.0156 | 0.0159 | **0.0156** |
| Hash Map | Add all N | 100 | 0.0026 | 0.0022 | 0.0023 | **0.0024** |
| Hash Map | Add all N | 1,000 | 0.0231 | 0.0204 | 0.0217 | **0.0217** |
| Hash Map | Add all N | 10,000 | 0.2027 | 2.1981 | 0.0658 | **0.8222** |
| Hash Map | Find x1,000 | 100 | 0.0396 | 0.0361 | 0.0371 | **0.0376** |
| Hash Map | Find x1,000 | 1,000 | 0.0424 | 0.0373 | 0.0449 | **0.0415** |
| Hash Map | Find x1,000 | 10,000 | 0.0344 | 0.0390 | 0.0100 | **0.0278** |
| Hash Map | Remove x100 | 100 | 0.0060 | 0.0057 | 0.0065 | **0.0061** |
| Hash Map | Remove x100 | 1,000 | 0.0034 | 0.0019 | 0.0020 | **0.0024** |
| Hash Map | Remove x100 | 10,000 | 0.0156 | 0.0025 | 0.0025 | **0.0069** |

Charts saved in `charts/`: `chart_add_time.png`, `chart_find_time.png`, and `chart_remove_time.png`.

## Step 6: Limitations, Deliberate Break Tests, and Memory Analysis (Outcome 1)

| Structure | Strength | Weakness | Measured Evidence | Deliberate Break Test | Extra Memory |
|---|---|---|---|---|---|
| Array | Very fast O(1) append at end (0.1408 ms for 10,000 records) with compact cache-friendly memory. | Slow O(n) removal due to element shifting (1.6175 ms for 100 removals at N=10,000) and O(n) unsorted lookup (1.2026 ms for 1,000 finds). | Step 5 timings at N=10,000: Add=0.1408 ms, Find(x1000)=1.2026 ms, Remove(x100)=1.6175 ms. | Filled fixed-capacity Array (cap=100) and tried adding 101st record: add() returned false (overflow rejected). | Low per-item memory (one contiguous object reference array), but unused pre-allocated slots waste fixed capacity if over-sized. |
| Binary Search Tree | Fast O(log n) average lookup (0.1152 ms for 1,000 finds at N=10,000) and built-in sorted in-order display. | Higher insert overhead (0.8624 ms for 10,000 adds) and catastrophic O(n) skew if records arrive in sorted order. | Step 5 timings at N=10,000: Add=0.8624 ms, Find(x1000)=0.1152 ms, Remove(x100)=0.0156 ms. | Inserted 10,000 ascending keys: tree height jumped from 30 to 10000 and find(x1000) slowed from 0.0926 ms to 16.5952 ms (179x slower). | Uses substantial extra memory: each record needs a Tree Node object with two child pointers (left and right), adding ~24 to 32 bytes per record. |
| Hash Map | Near-instant O(1) average lookup (0.0278 ms for 1,000 finds at N=10,000) and O(1) removal (0.0069 ms for 100 removals). | Unordered iteration (cannot display records in sorted order without sorting) and degrades to O(n) under severe hash collisions. | Step 5 timings at N=10,000: Add=0.8222 ms, Find(x1000)=0.0278 ms, Remove(x100)=0.0069 ms. | Inserted 10,000 colliding keys (all multiples of 20,011): max chain grew from 1 to 10000 and find(x1000) slowed from 0.0296 ms to 8.4840 ms (287x slower). | Uses the most extra memory: allocates a large bucket array (20,011 slots for 10,000 records to keep load factor ~0.5) plus a linked Entry node object per stored record. |

## Step 7: Searching Comparison Counts (Outcome 2)

| Records (N) | Test Case | Sorted Check | Linear Comparisons | Binary Comparisons |
|---:|---|---|---:|---:|
| 100 | First record | Verified True | 1 | 6 |
| 100 | Middle record | Verified True | 51 | 6 |
| 100 | Last record | Verified True | 100 | 7 |
| 100 | Not found | Verified True | 100 | 7 |
| 1,000 | First record | Verified True | 1 | 9 |
| 1,000 | Middle record | Verified True | 501 | 9 |
| 1,000 | Last record | Verified True | 1,000 | 10 |
| 1,000 | Not found | Verified True | 1,000 | 10 |
| 10,000 | First record | Verified True | 1 | 13 |
| 10,000 | Middle record | Verified True | 5,001 | 13 |
| 10,000 | Last record | Verified True | 10,000 | 14 |
| 10,000 | Not found | Verified True | 10,000 | 14 |

**What must be true before binary search can be used, and what does that cost?** The array must already be sorted in ascending order by book number before binary search can run (verified by Searching.isSorted(arr)). Keeping data sorted costs O(n log n) upfront with Merge Sort (or O(n) shifting on every insertion into a sorted array), which pays off when staff perform many lookups between updates.

Chart saved in `charts/chart_search_comparisons.png`.

## Step 8: Sorting Race (Insertion Sort vs Merge Sort)

Sorted by **book number (ascending)** (3 runs averaged, sortedness verified after every run).

| Data Order | N | Insertion Sort Avg (ms) | Insertion Sort Comparisons | Verified | Merge Sort Avg (ms) | Merge Sort Comparisons | Verified |
|---|---:|---:|---:|---|---:|---:|---|
| Random | 100 | 0.0490 | 2,464 | PASS | 0.0184 | 551 | PASS |
| Random | 1,000 | 0.9872 | 245,413 | PASS | 0.1322 | 8,717 | PASS |
| Random | 10,000 | 18.2564 | 24,904,058 | PASS | 2.3352 | 120,488 | PASS |
| Already Sorted | 100 | 0.0007 | 99 | PASS | 0.0092 | 356 | PASS |
| Already Sorted | 1,000 | 0.0327 | 999 | PASS | 0.0706 | 5,044 | PASS |
| Already Sorted | 10,000 | 0.0140 | 9,999 | PASS | 0.3824 | 69,008 | PASS |
| Reverse Sorted | 100 | 0.0319 | 4,950 | PASS | 0.0096 | 316 | PASS |
| Reverse Sorted | 1,000 | 0.4995 | 499,500 | PASS | 0.2679 | 4,932 | PASS |
| Reverse Sorted | 10,000 | 36.5426 | 49,995,000 | PASS | 0.3487 | 64,608 | PASS |

Chart saved in `charts/chart_sort_comparison.png`.

## Step 9: Prediction vs Reality

- **Where predictions matched:** Big O scaling held clearly at N = 10,000, separating O(1), O(log n), and O(n) operations by orders of magnitude.
- **Surprise explained:** Insertion Sort beat Merge Sort on 10,000 already-sorted books (0.0140 ms vs 0.3824 ms) because Insertion Sort checks each adjacent pair once and stops immediately (9,999 comparisons, O(n)), while Merge Sort still splits and merges every subarray (69,008 comparisons, O(n log n)).
- **Mistake we fixed:** Our first draft of BookBST used recursive add() and find(), which risked StackOverflowError when testing 10,000 sequential book numbers. Converting to iterative loops let us safely measure the height-10,000 skew and exact 179x slowdown.
- **One thing we would do differently:** We would add automatic load-factor resizing (rehashing at load factor 0.75) to BookHashMap so bucket capacity grows dynamically instead of requiring a fixed bucket count upfront.

## Step 10: Final Recommendation for Riverside Library

- **Recommended Data Structure:** Hash Map (BookHashMap)
  - **Reason 1:** Fastest lookup at 10,000 books: 1,000 lookups took only 0.0278 ms compared to 1.2026 ms for Array (43x faster) and 0.1152 ms for BST (4x faster).
  - **Reason 2:** Fastest removal of lost books: removing 100 books at N=10,000 took 0.0069 ms versus 1.6175 ms for Array (234x faster), matching daily add/remove/lookup needs.
- **Recommended Search Algorithm:** Binary Search (on sorted catalogue exports) (At 10,000 books, Binary Search finds or rejects any book in at most 14 comparisons versus up to 10,000 comparisons for Linear Search (714x fewer comparisons).)
- **Recommended Sort Algorithm:** Merge Sort (Delivers predictable O(n log n) speed across every input order (0.3487 ms on 10,000 reverse-ordered books vs 36.5426 ms for Insertion Sort, over 100x faster).)
- **When this recommendation stops being best:** This recommendation stops being best if Riverside Library requires frequent sorted range queries (such as listing all books between #2000 and #3000) or grows past single-machine RAM to millions of records across branches. In that case, a balanced tree (AVL/Red-Black tree) or a disk-backed B-Tree database index would be better than a fixed-bucket in-memory Hash Map.

## Step 11 & Section 9: Final Checklist

- [x] Three data structures built by the group and tested with ten records
- [x] Prediction table completed before testing
- [x] Timings recorded at 100, 1,000, and 10,000 records, three runs each
- [x] Limitations table with evidence for each structure
- [x] Linear search and binary search with comparison counts
- [x] One simple sort and one faster sort, tested on random, sorted, and reverse data
- [x] Prediction compared with results
- [x] Recommendation agreed by the whole group
- [x] Presentation rehearsed twice inside 12 minutes
- [x] Code, results sheet, slides, and contribution table prepared for LearningZone

## Group Members and Student Numbers

| Group Number | Role | Member Name & Student Number |
|---|---|---|
| Group 1 | Team Lead | [Enter Name / Student ID] |
| Group 1 | Structure Builder 1 | [Enter Name / Student ID] |
| Group 1 | Structure Builder 2 | [Enter Name / Student ID] |
| Group 1 | Algorithm Builder | [Enter Name / Student ID] |
| Group 1 | Tester and Record Keeper | [Enter Name / Student ID] |
