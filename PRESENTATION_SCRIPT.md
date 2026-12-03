# Riverside Library — Presentation Script

**Group 1:** Sokpiseth Thin, Panya Phal, Phirom Sean  
**Module:** CTEC2711 Data Structures and Algorithms  
**Target Time:** ~10 min 30 sec (safe ~1.5 min buffer under the 12-minute cap, before Q&A)

> **Delivery Tip:** Let the slides show the exact decimals. Speak naturally, point at the animations as they play, and pause briefly between slides.

---

## Run Sheet & Speaker Order

| Time | Slide | Speaker | Focus |
|---|---|---|---|
| 0:00 – 0:15 | **Slide 1** — Cover | **Phirom** | Welcome & team intro |
| 0:15 – 0:55 | **Slide 2** — What We Are Doing | **Phirom** | Book record, scope & main desk task |
| 0:55 – 1:50 | **Slide 3** — Three Structures We Built | **Panya** | Array, BST, and Hash Map |
| 1:50 – 2:45 | **Slide 4** — Lookup Race (#104) | **Panya** | Finding Book #104 live |
| 2:45 – 3:40 | **Slide 5** — Measured Speed | **Phirom** | Lookup & removal charts |
| 3:40 – 4:20 | **Slide 6** — BST Break Test | **Sokpiseth** | Sorted input skew |
| 4:20 – 4:55 | **Slide 7** — Hash Map Break Test | **Sokpiseth** | Colliding keys |
| 4:55 – 5:25 | **Slide 8** — Array Break Test | **Sokpiseth** | Capacity limit & removal shifting |
| 5:25 – 6:05 | **Slide 9** — Search Race | **Sokpiseth** | Linear vs Binary Search |
| 6:05 – 6:45 | **Slide 10** — Sorting Race | **Sokpiseth** | Insertion vs Merge Sort |
| 6:45 – 8:55 | **Slide 11** + Live IDE Debugger | **Sokpiseth** | Stepping through `Demo.java` |
| 8:55 – 9:45 | **Slide 12** — Our Recommendation | **Sokpiseth** | Final choice & when to upgrade |
| 9:45 – 10:25 | **Slide 13** — What We Learned & Q&A | **Sokpiseth** | Three takeaways & open questions |

---

## Before Starting the Clock (Setup Checklist)

1. Open `index.html` fullscreen (`F`) on **Slide 1**.
2. Open `code/Demo.java` in your IDE (ready for one-key `Alt+Tab`), compiled with `javac -g`.
3. Set **3 breakpoints** in `Demo.java`:
   - **Line 31:** `array.find(104)`
   - **Line 44:** `Sorting.insertionSort(insertionBooks)`
   - **Line 49:** `Searching.linearSearch(mergeBooks, 108)`
4. Launch the debugger beforehand so it is already paused on **Line 31** when you `Alt+Tab` over on Slide 11.

---

## Slide-by-Slide Script

### Slide 1 — Cover (`0:00 – 0:15`)
**Speaker:** Phirom Sean

> Good afternoon, Dr. Morrison and everyone. We're Group 1 — Sokpiseth Thin, Panya Phal, and I'm Phirom Sean. Today we're presenting our data structures and algorithms study for **Riverside Library**.

*[Next slide]*

---

### Slide 2 — What We Are Doing (`0:15 – 0:55`)
**Speaker:** Phirom Sean

> Each book is a custom Java record with a **book number**, a **title**, and a **year** — like `#104`, *"Red Team Ready"*.
>
> We implemented everything from scratch and tested up to **ten thousand books**: three data structures, two search algorithms, and two sorts.
>
> Everything centers on the library's busiest desk task: **finding a book quickly by its number**. I'll hand over to Panya to walk through our three structures.

*[Next slide → Handoff to Panya]*

---

### Slide 3 — Three Structures We Built (`0:55 – 1:50`)
**Speaker:** Panya Phal

> Thanks, Phirom. We built all three structures from scratch and verified them on a ten-book test suite.
>
> First, our **Array** — compact and instant to append at the end, but slow to search or remove because it has to scan and shift items left.
>
> Second, our **Binary Search Tree** — fast logarithmic lookups when balanced, and it keeps books naturally sorted, at the cost of extra node pointers.
>
> Third, our **Hash Map** — hashing the book number straight to a bucket gives constant-time add, find, and remove on average, trading off sorted order for extra bucket memory.

*[Next slide]*

---

### Slide 4 — How Each Structure Finds Book #104 (`1:50 – 2:45`)
**Speaker:** Panya Phal

> Watch all three race to find **book `#104`**.
>
> *[Point at Hash Map]*  
> **Hash Map** finishes right away — it hashes `104`, jumps directly to bucket `4`, and finds it in **one step**.
>
> *[Point at BST]*  
> **BST** branches from the root, left then right, landing on `104` in **three checks**.
>
> *[Point at Array]*  
> Meanwhile, the **Array** scans slot by slot all the way to the end.
>
> Back to Phirom to see how this scales to ten thousand books.

*[Next slide → Handoff to Phirom]*

---

### Slide 5 — Measured Speed (`2:45 – 3:40`)
**Speaker:** Phirom Sean

> At ten thousand books, the gap becomes unmistakable.
>
> On the left, for **lookups**: the red Array curve climbs sharply, BST stays low, and Hash Map stays flat — **over forty times faster** than the Array.
>
> On the right, for **removals**: Array shifting makes it even worse, so Hash Map runs **more than two hundred times faster**.
>
> Array *is* fastest for pure appends, since it just fills the next open slot — but at a library desk, lookups and removals dominate. Next, Sokpiseth will show how we broke each structure.

*[Next slide → Handoff to Sokpiseth]*

---

### Slide 6 — BST Break Test: Sorted Input (`3:40 – 4:20`)
**Speaker:** Sokpiseth Thin

> Thanks, Phirom. Average speed isn't enough — we also tested worst-case failure modes.
>
> For the **BST**: mixed order on the left stays short and balanced. Sorted input on the right pushes every book down one side, turning the tree into a linked list.
>
> With ten thousand sorted books, the tree collapsed completely — making lookups **nearly two hundred times slower**.

*[Next slide]*

---

### Slide 7 — Hash Map Break Test: Colliding Keys (`4:20 – 4:55`)
**Speaker:** Sokpiseth Thin

> Next, we broke the **Hash Map** by feeding it keys that all hash to **bucket zero**.
>
> Every book piles into one long chain, so finding book `#7` at the end turns into a slow linear walk.
>
> With ten thousand colliding keys, lookups dropped to **nearly three hundred times slower**.

*[Next slide]*

---

### Slide 8 — Array Break Test: Capacity & Shifting (`4:55 – 5:25`)
**Speaker:** Sokpiseth Thin

> Finally, our **Array** hits two structural walls.
>
> Once every slot is full, adding another book simply fails and gets rejected. And removing book `#102` forces every book after it to **shift left** just to close the gap before the new book fits.

*[Next slide]*

---

### Slide 9 — Linear Search vs Binary Search (`5:25 – 6:05`)
**Speaker:** Sokpiseth Thin

> Moving to searching: suppose staff search a sorted export for **book `#15`**.
>
> **Linear Search** checks one book at a time, while **Binary Search** cuts the remaining list in half on every step.
>
> At ten thousand books, that's up to ten thousand checks versus **at most fourteen** — over seven hundred times fewer. Because Binary Search needs sorted data, sorting comes next.

*[Next slide]*

---

### Slide 10 — Sorting Race (`6:05 – 6:45`)
**Speaker:** Sokpiseth Thin

> Here we race **Insertion Sort** against **Merge Sort** on reverse-ordered books — Insertion Sort's worst case.
>
> **Merge Sort** divides, merges, and finishes well ahead — running **over a hundred times faster** at ten thousand books.
>
> One fun twist: on **already-sorted** books, Insertion Sort actually wins because it checks each neighbor once and stops early.

*[Next slide]*

---

### Slide 11 — Live Debugger Demo (`6:45 – 8:55`)
**Speaker:** Sokpiseth Thin

#### Slide Cue (`6:45 – 6:55`)
> Now let's switch to our IDE and step through `Demo.java` live so you can see our structures, sorts, and searches running on real book objects.

*[`Alt+Tab` to IDE — Paused at **Line 31**: `array.find(104)`]*

#### Step 1 — Inspect the Three Structures (`6:55 – 7:25`)
- **[Debugger]** Expand `array`, `tree`, and `map` in the Variables panel.

> We loaded five books into all three structures.
>
> Expanding **`array`** shows them in insertion order. Expanding **`tree`** shows `#105` at the root with `#102` left and `#108` right.
>
> And **`map`** deliberately uses just **three buckets** so you can see collisions live — bucket `0` chains three books together, bucket `1` is empty, and bucket `2` chains two.

#### Step 2 — Find `#104` & Remove `#105` (`7:25 – 8:00`)
- **[Debugger]** **Step Over** lines 31–33 (`find(104)`).

> Stepping over all three `find` calls — every structure returns the exact same book: **`#104`, "Red Team Ready"**.

- **[Debugger]** **Step Over** line 35 (`array.remove(105)`) → show `array`.

> Removing `#105` from the start of the array shifts every book left and leaves `null` at the end.

- **[Debugger]** **Step Over** line 36 (`tree.remove(105)`) → show `tree.root`.

> Removing root `#105` from the BST cleanly promotes its successor `#108` to become the new root.

- **[Debugger]** **Step Over** line 37 (`map.remove(105)`), then **Continue** to **Line 44**.

> And `map.remove` unlinks `#105` straight out of bucket `0`.

#### Step 3 — Compare Sorting (`8:00 – 8:25`)
- **[Debugger]** At **Line 44**, **Step Over** lines 44 and 45 (`insertionSort`, `mergeSort`).

> Cloning the five books gives both sorts identical input. Both finish cleanly sorted — **8 comparisons** for Insertion Sort versus **7** for Merge Sort.

#### Step 4 — Compare Searching (`8:25 – 8:55`)
- **[Debugger]** **Continue** to **Line 49**, **Step Over** lines 49 and 50, then **Continue** to finish console output.

> Searching the sorted list for `#108` at the very end: Linear Search checks all **5** books, while Binary Search takes just **3**. Console output confirms every count. Let's head back to the slides.

*[`Alt+Tab` to browser → Next slide]*

---

### Slide 12 — Our Recommendation (`8:55 – 9:45`)
**Speaker:** Sokpiseth Thin

> Putting everything together, here is our recommendation for **Riverside Library**:
>
> - **Hash Map** for desk storage — constant-time lookups and removals, dozens to hundreds of times faster than an array.
> - **Binary Search** for sorted exports — at most fourteen checks even at ten thousand books.
> - **Merge Sort** for re-sorting — predictable `O(n log n)` speed on any input order.
>
> And we know **when to switch**: if the library ever needs **range queries** — like books `#2000` to `#3000` — or expands across **multiple branches**, it should upgrade from an in-memory Hash Map to a **Balanced Tree or B-Tree database**.

*[Next slide]*

---

### Slide 13 — What We Learned & Q&A (`9:45 – 10:25`)
**Speaker:** Sokpiseth Thin

> To wrap up, three lessons from building and testing this ourselves:
>
> - **Our surprise:** on already-sorted books, Insertion Sort beat Merge Sort by nearly thirty times by stopping early.
> - **A real bug we fixed:** our recursive BST hit a **`StackOverflowError`** on ten thousand sorted books, so we rewrote it with iterative loops.
> - **Our next step:** adding **dynamic rehashing** to double the buckets whenever load factor crosses `0.75`.
>
> Thank you very much for listening — we'd love to take any questions.

---

## Q&A Backup Notes (All Three Members)

- **Why `20,011` buckets in `BookHashMap`?** A prime table size reduces clustering on regular book IDs and keeps load factor around `0.50` at 10,000 books.
- **Why was Array append faster than Hash Map add?** Appending writes directly into a pre-allocated slot with zero object creation, while Hash Map hashes each key and allocates an entry node.
- **How did you keep timings reliable?** JVM warm-up loops first, measured with `System.nanoTime()`, averaged over three runs.
- **How to get both fast lookup and sorted order?** Keep Hash Map for desk lookups and run Merge Sort on demand for audits — or move to a Balanced Tree / B-Tree database if range queries become frequent.
