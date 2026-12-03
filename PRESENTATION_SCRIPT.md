# Riverside Library Presentation Script (Target: ~10 min 45 sec)

**Module:** CTEC2711 Data Structures and Algorithms  
**Group 1:** Sokpiseth Thin, Panya Phal, Phirom Sean  
**Deck:** [index.html](index.html) (4K 60 fps) | **Live Demo:** [code/Demo.java](code/Demo.java)  
**Pacing:** ~960 spoken words (~7.5–8 min speaking at 120–130 wpm + ~2.5–3 min for animation beats, speaker handoffs, and live IDE debugger stepping = **~10:30–10:45 total**, leaving over a minute of safety buffer under 12:00 before Q&A).

---

## Timing Overview & Speaker Handoffs

| Time | Dur | Slide | Speaker | Focus |
|---|---|---|---|---|
| 0:00 – 0:20 | 20s | **Slide 1** — Cover | Phirom Sean | Group intro & topic |
| 0:20 – 1:00 | 40s | **Slide 2** — What We Are Doing | Phirom Sean | Book record, scope, main desk task |
| 1:00 – 1:55 | 55s | **Slide 3** — Three Structures We Built | Panya Phal | Array, BST, Hash Map trade-offs |
| 1:55 – 2:55 | 60s | **Slide 4** — Lookup Race (#104) | Panya Phal | Live Book #104 race |
| 2:55 – 3:55 | 60s | **Slide 5** — Measured Benchmarks | Phirom Sean | 100–10,000 books timing curves |
| 3:55 – 4:35 | 40s | **Slide 6** — BST Break Test | Sokpiseth Thin | Sorted input skew (179× slower) |
| 4:35 – 5:15 | 40s | **Slide 7** — Hash Map Break Test | Sokpiseth Thin | Colliding keys (287× slower) |
| 5:15 – 5:45 | 30s | **Slide 8** — Array Break Test | Sokpiseth Thin | Fixed capacity & left-shift removal |
| 5:45 – 6:25 | 40s | **Slide 9** — Search Race | Sokpiseth Thin | Linear vs Binary Search (714× fewer) |
| 6:25 – 7:05 | 40s | **Slide 10** — Sorting Race | Sokpiseth Thin | Insertion vs Merge Sort (105× faster) |
| 7:05 – 9:15 | 2m 10s | **Slide 11** + Live Debugger (`Demo.java`) | Sokpiseth Thin | 3 breakpoints: inspect, remove, sort, search |
| 9:15 – 10:05 | 50s | **Slide 12** — Our Recommendation | Sokpiseth Thin | Final stack & when to switch |
| 10:05 – 10:45 | 40s | **Slide 13** — What We Learned & Q&A | Sokpiseth Thin | Surprise, bug fix, next step, Q&A |

---

## Pre-Presentation Setup (Before Starting the Clock)

1. Open `index.html` in fullscreen (`F`) on **Slide 1**.
2. Open your IDE with `code/Demo.java` in a separate window (for one-key `Alt+Tab`), compiled with `javac -g`.
3. Set **3 breakpoints** in `Demo.java`:
   - **Line 31:** `Book arrayResult = array.find(104);`
   - **Line 44:** `long insertionCount = Sorting.insertionSort(insertionBooks);`
   - **Line 49:** `Searching.SearchResult linear = Searching.linearSearch(mergeBooks, 108);`
4. Start the debugger beforehand so it is already paused at **Line 31** when you `Alt+Tab` over on Slide 11.

---

## Slide-by-Slide Script

### Slide 1 — Cover (`0:00 – 0:20` | 20s)
**Speaker:** Phirom Sean

> Good afternoon, Dr. Morrison and everyone. We are Group 1 — Sokpiseth Thin, Panya Phal, and myself, Phirom Sean. Today we present our data structures and algorithms evaluation for **Riverside Library**.

*[Advance to Slide 2]*

---

### Slide 2 — What We Are Doing (`0:20 – 1:00` | 40s)
**Speaker:** Phirom Sean

> Each book is a custom Java record with three fields: book number — like `#104`, *"Red Team Ready"*, `2026`.
>
> We implemented everything from scratch in Java and tested at **100**, **1,000**, and **10,000 books**: three data structures — Array, BST, and Hash Map; two searches — Linear and Binary; and two sorts — Insertion and Merge.
>
> Our core desk task is **finding a book by its number** during checkouts and returns. I will hand over to Panya to introduce our three structures.

*[Advance to Slide 3 — Handoff to Panya]*

---

### Slide 3 — Three Structures We Built (`1:00 – 1:55` | 55s)
**Speaker:** Panya Phal

> Thank you, Phirom. We built all three structures from scratch and verified them on a 10-book test suite.
>
> First, **`BookArray`**: compact and `O(1)` to append, but `O(n)` to scan for a book and `O(n)` to shift elements left on removal.
>
> Second, **`BookBST`**: `O(log n)` average for add, find, and remove, keeping books naturally sorted at the cost of node pointers.
>
> Third, **`BookHashMap`**: separate chaining gives `O(1)` average add, find, and remove directly by bucket, trading off ordering and extra bucket memory.

*[Advance to Slide 4]*

---

### Slide 4 — How Each Structure Finds Book #104 (`1:55 – 2:55` | 60s)
**Speaker:** Panya Phal

> Watch all three race to find **Book #104**.
>
> *[Hash Map finishes first]*  
> **Hash Map** computes `hash(104) = 4` and jumps straight to bucket `4` in one step — **0.03 ms** for 1,000 lookups at 10,000 books, **43× faster** than Array.
>
> *[BST finishes second]*  
> **BST** steps from `105` to `102` to `104` — just **3 checks**, averaging **0.12 ms**, **10× faster** than Array.
>
> *[Array finishes last]*  
> **Array** scans slot by slot to the end — **8 checks**, taking **1.20 ms** at scale.
>
> Back to Phirom for our benchmark curves.

*[Advance to Slide 5 — Handoff to Phirom]*

---

### Slide 5 — Measured Speed from 100 to 10,000 Books (`2:55 – 3:55` | 60s)
**Speaker:** Phirom Sean

> These charts show 3-run Java averages after JVM warm-up across 100 to 10,000 books.
>
> Left — **1,000 lookups**: Array climbs sharply to **1.20 ms**, BST stays at **0.12 ms**, and Hash Map stays flat at **0.03 ms** — **43× faster** than Array.
>
> Right — **100 removals**: Array shifting reaches **1.62 ms**, while Hash Map takes **0.007 ms** — **234× faster**.
>
> Array is fastest for pure appends at **0.14 ms** for 10,000 adds, but lookups and removals dominate desk work. Next, Sokpiseth will show our break tests.

*[Advance to Slide 6 — Handoff to Sokpiseth]*

---

### Slide 6 — BST Break Test: Sorted Input (`3:55 – 4:35` | 40s)
**Speaker:** Sokpiseth Thin

> Thanks, Phirom. To test worst-case limits, we deliberately broke each structure.
>
> For the **BST**: mixed order on the left stays balanced at height `3`, finding `#107` in `3` checks — `O(log n)`.
>
> Sorted order on the right chains every node down one branch, collapsing the tree into a linked list — `O(n)`.
>
> At 10,000 sorted books, height grew from **30 to 10,000**, making lookups **179× slower** — **0.09** to **16.60 ms**.

*[Advance to Slide 7]*

---

### Slide 7 — Hash Map Break Test: Colliding Keys (`4:35 – 5:15` | 40s)
**Speaker:** Sokpiseth Thin

> Next, the **Hash Map**. When every key is a multiple of the bucket count, `key % 7` forces every book into **bucket 0** as one linked list.
>
> Finding `#7` at the tail walks the entire chain — degrading from `O(1)` to `O(n)`.
>
> At 10,000 multiples of our prime table size `20,011`, the max chain hit **10,000**, slowing lookups **287×** — **0.03** to **8.48 ms**.

*[Advance to Slide 8]*

---

### Slide 8 — Array Break Test: Capacity & Shifting (`5:15 – 5:45` | 30s)
**Speaker:** Sokpiseth Thin

> Finally, the **Array** shows two hard limits.
>
> Once full, `add(106)` returns `false` — in our capacity-100 test, the 101st book was rejected.
>
> And removing `#102` forces an `O(n)` left-shift of every following book before `#106` can fit.

*[Advance to Slide 9]*

---

### Slide 9 — Linear Search vs Binary Search (`5:45 – 6:25` | 40s)
**Speaker:** Sokpiseth Thin

> For searching sorted catalogue exports, watch **Book #15** across 16 books.
>
> **Linear Search** checks one by one — `15` checks. **Binary Search** halves the range each step — just `4`.
>
> At 10,000 books, that is up to **10,000** checks versus **at most 14** — **714× fewer**. Because Binary Search requires sorted input, sorting speed matters next.

*[Advance to Slide 10]*

---

### Slide 10 — Sorting Race: Reverse-Ordered Books (`6:25 – 7:05` | 40s)
**Speaker:** Sokpiseth Thin

> On reverse-ordered books, **Merge Sort** (`O(n log n)`) finishes in `12` comparisons while **Insertion Sort** (`O(n²)`) keeps swapping.
>
> At 10,000 books, Merge Sort takes **0.35 ms** versus **36.54 ms** — **105× faster**.
>
> The twist: on **already-sorted** books, Insertion Sort actually wins (**0.014** vs **0.382 ms**) by stopping early in `O(n)`.

*[Advance to Slide 11]*

---

### Slide 11 — Live Debugger Demo (`7:05 – 9:15` | 2 min 10 sec)
**Speaker:** Sokpiseth Thin

#### Slide 11 Cue (`7:05 – 7:15` | 10s)
> Now let's verify our code live in the Java debugger with `Demo.java`, running five books through all structures, sorts, and searches.

*[`Alt+Tab` to IDE — Paused at **Breakpoint 1: Line 31** (`array.find(104)`)]*

#### Debugger Step 1: Inspect Structures (`7:15 – 7:45` | 30s)
- **[Action]** Expand `array`, `tree`, and `map` in the Variables pane.
> We loaded five books: `105, 102, 108, 101, 104`.
> - `array` holds them in insertion order.
> - `tree` has root `#105`, left `#102`, right `#108`.
> - `map` uses just **3 buckets** so you can see collisions: bucket `0` chains `108 → 102 → 105`, bucket `1` is `null`, bucket `2` chains `104 → 101`.

#### Debugger Step 2: Find #104 & Remove #105 (`7:45 – 8:20` | 35s)
- **[Action]** **Step Over** lines 31–33 (`find(104)`).
> All three `find(104)` calls return `Book #104 | Red Team Ready (2026)`.
- **[Action]** **Step Over** line 35 (`array.remove(105)`) → show `array`.
> Removing `#105` from index `0` shifts every book left and nulls slot `4`.
- **[Action]** **Step Over** line 36 (`tree.remove(105)`) → show `tree.root`.
> Removing root `#105` promotes its in-order successor `#108` to root.
- **[Action]** **Step Over** line 37 (`map.remove(105)`) → **Continue** to **Breakpoint 2: Line 44**.
> And `map.remove` unlinks `#105` from bucket `0`.

#### Debugger Step 3: Compare Sorts (`8:20 – 8:45` | 25s)
- **[Action]** At **Line 44**, **Step Over** lines 44 and 45 (`insertionSort`, `mergeSort`).
> Sorting identical clones gives `[101, 102, 104, 105, 108]`: `insertionCount = 8`, `mergeCount = 7`.

#### Debugger Step 4: Compare Searches (`8:45 – 9:15` | 30s)
- **[Action]** **Continue** to **Breakpoint 3: Line 49**. **Step Over** lines 49 and 50, then **Continue** to finish console output.
> Searching for `#108` at the last slot: `linear.comparisons = 5`, while `binary.comparisons = 3`. Console output confirms every count. Back to the slides for our recommendation.

*[`Alt+Tab` to browser — Advance to Slide 12]*

---

### Slide 12 — Our Recommendation for Riverside Library (`9:15 – 10:05` | 50s)
**Speaker:** Sokpiseth Thin

> Based on our evidence, we recommend:
> - **Hash Map** for desk storage: `O(1)` jumps, **43× faster lookups**, **234× faster removals**.
> - **Binary Search** on sorted exports: at most **14 checks** for 10,000 books — **714× fewer**.
> - **Merge Sort** for re-sorting: guaranteed `O(n log n)`, **105× faster** on reverse input.
>
> Finally, **when to switch**: if Riverside Library needs **range queries** like `#2000` to `#3000`, or expands to **multiple branches**, upgrade from an in-memory Hash Map to a **Balanced Tree or B-Tree database**.

*[Advance to Slide 13]*

---

### Slide 13 — What We Learned & Q&A (`10:05 – 10:45` | 40s)
**Speaker:** Sokpiseth Thin

> Three lessons from building and testing this ourselves:
> - **Surprise:** Insertion Sort beat Merge Sort **27×** on sorted data by stopping early in `O(n)`.
> - **Bug Fixed:** Our recursive BST hit a **`StackOverflowError`** on 10,000 sorted books, so we rewrote it iteratively in `O(1)` stack space.
> - **Next Step:** Add **dynamic rehashing** to double the bucket array whenever load factor exceeds `0.75`.
>
> Thank you — we are happy to take any questions.

---

## Quick Q&A Cheat Sheet (`12:00 – 15:00` | All Three Members)

- **Why prime bucket count `20,011`?** Minimizes clustering on periodic book IDs and keeps load factor at `~0.50` for 10,000 books.
- **Why was Array `add` faster than Hash Map (`0.14` vs `0.82 ms`)?** Direct slot write with zero object allocation, versus allocating an `Entry` node and hashing per book.
- **Why `System.nanoTime()` + warm-up?** Sub-millisecond resolution after JIT compilation stabilizes, averaged over 3 runs.
- **How to support both `O(1)` lookups and sorted reports?** Use Hash Map for desk lookups and Merge Sort on demand for audits — or move to a Balanced Tree / B-Tree DB if range queries become frequent.
