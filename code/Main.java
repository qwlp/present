// Authors: Sokpiseth Thin, Panya Phal, Phirom Sean
// Group 1: Riverside Library
// Runs Step 4 correctness tests, Step 5 timing benchmarks, Step 6 break tests,
// Step 7 searching comparison tests, and Step 8 sorting race benchmarks.

import java.io.FileWriter;
import java.io.IOException;
import java.io.PrintWriter;
import java.util.Locale;
import java.util.Random;

/**
 * Runs correctness tests, timing benchmarks, deliberate break tests, searches
 * and sorting experiments for the Riverside Library project.
 *
 * @author Sokpiseth Thin
 * @author Panya Phal
 * @author Phirom Sean
 */
public class Main {
    /**
     * Creates an instance; the experiment operations are available as static methods.
     */
    public Main() {
    }

    /** A visible checksum that consumes results during measured operations. */
    private static volatile long sink = 0;

    /**
     * Creates unique book numbers starting at 10,000 and shuffles them reproducibly.
     *
     * @param n the non-negative number of books
     * @param seed the seed used for the Fisher-Yates shuffle
     * @return the generated books in shuffled insertion order
     */
    private static Book[] generateRandomBooks(int n, long seed) {
        int[] ids = new int[n];
        for (int i = 0; i < n; i++) {
            ids[i] = 10000 + i;
        }
        Random rng = new Random(seed);
        for (int i = n - 1; i > 0; i--) {
            int j = rng.nextInt(i + 1);
            int tmp = ids[i];
            ids[i] = ids[j];
            ids[j] = tmp;
        }
        Book[] books = new Book[n];
        for (int i = 0; i < n; i++) {
            books[i] = new Book(ids[i], "Library Book " + ids[i], 1980 + (ids[i] % 46));
        }
        return books;
    }

    /**
     * Copies the array of references so two sorts can use identical input order.
     *
     * @param src the non-null source array
     * @return a separate array referencing the same books
     */
    private static Book[] copyBooks(Book[] src) {
        Book[] copy = new Book[src.length];
        for (int i = 0; i < src.length; i++) {
            copy[i] = src[i];
        }
        return copy;
    }

    /**
     * Creates books with ascending numbers starting at 10,000.
     *
     * @param n the non-negative number of books
     * @return the generated books in ascending order
     */
    private static Book[] generateSortedBooks(int n) {
        Book[] books = new Book[n];
        for (int i = 0; i < n; i++) {
            int id = 10000 + i;
            books[i] = new Book(id, "Library Book " + id, 1980 + (i % 46));
        }
        return books;
    }

    /**
     * Creates books with descending numbers ending at 10,000.
     *
     * @param n the non-negative number of books
     * @return the generated books in descending order
     */
    private static Book[] generateReverseBooks(int n) {
        Book[] books = new Book[n];
        for (int i = 0; i < n; i++) {
            int id = 10000 + (n - 1 - i);
            books[i] = new Book(id, "Library Book " + id, 1980 + (i % 46));
        }
        return books;
    }

    /**
     * Runs and prints the six ten-book tests for each structure, including display after removal.
     *
     * @throws IllegalStateException if a removal leaves the wrong size or retains book 104
     */
    private static void runStep4Tests() {
        System.out.println("=== STEP 4: TEN-RECORD FUNCTIONAL TESTS (RIVERSIDE LIBRARY) ===");
        Book[] sample = new Book[] {
            new Book(105, "The Quantum Shield", 2026),
            new Book(102, "Outprepared", 2025),
            new Book(108, "Outprepared II", 2026),
            new Book(101, "AI & Cybersecurity: Game Changer", 2025),
            new Book(110, "The Women In The White Sheets", 2025),
            new Book(104, "Red Team Ready", 2026),
            new Book(107, "Tropical Botany Handbook", 2017),
            new Book(103, "Clean Code Practices", 2023),
            new Book(109, "Southeast Asian Economics", 2016),
            new Book(106, "Discrete Mathematics", 2024)
        };

        BookArray array = new BookArray(20);
        BookBST bst = new BookBST();
        BookHashMap map = new BookHashMap(31);

        for (Book b : sample) {
            array.add(b);
            bst.add(b);
            map.add(b);
        }

        System.out.println("\n[BookArray] Size after adding 10: " + array.getSize());
        array.display();
        System.out.println("  Find #104 (exists): " + array.find(104));
        System.out.println("  Find #999 (missing): " + array.find(999));
        System.out.println("  Remove #104: " + array.remove(104) + " | New size: " + array.getSize());
        System.out.println("  After removal (#104 must be absent):");
        array.display();
        if (array.find(104) != null || array.getSize() != 9) {
            throw new IllegalStateException("Array removal test failed.");
        }

        System.out.println("\n[BookBST] Size after adding 10: " + bst.getSize());
        bst.display();
        System.out.println("  Find #104 (exists): " + bst.find(104));
        System.out.println("  Find #999 (missing): " + bst.find(999));
        System.out.println("  Remove #104: " + bst.remove(104) + " | New size: " + bst.getSize());
        System.out.println("  After removal (#104 must be absent):");
        bst.display();
        if (bst.find(104) != null || bst.getSize() != 9) {
            throw new IllegalStateException("BST removal test failed.");
        }

        System.out.println("\n[BookHashMap] Size after adding 10: " + map.getSize());
        map.display();
        System.out.println("  Find #104 (exists): " + map.find(104));
        System.out.println("  Find #999 (missing): " + map.find(999));
        System.out.println("  Remove #104: " + map.remove(104) + " | New size: " + map.getSize());
        System.out.println("  After removal (#104 must be absent):");
        map.display();
        if (map.find(104) != null || map.getSize() != 9) {
            throw new IllegalStateException("Hash map removal test failed.");
        }
    }

    /**
     * Exercises operations before measurement to begin JVM warm-up.
     * Short measured runs can still contain JIT and scheduling noise.
     */
    private static void warmUp() {
        Book[] data = generateRandomBooks(1000, 99L);
        BookArray arr = new BookArray(1000);
        BookBST bst = new BookBST();
        BookHashMap map = new BookHashMap(2003);
        for (Book b : data) {
            arr.add(b);
            bst.add(b);
            map.add(b);
        }
        for (int i = 0; i < 500; i++) {
            int key = data[i % data.length].getBookNumber();
            sink += arr.find(key).getBookNumber();
            sink += bst.find(key).getBookNumber();
            sink += map.find(key).getBookNumber();
        }
        Book[] s1 = copyBooks(data);
        Book[] s2 = copyBooks(data);
        sink += Sorting.insertionSort(s1);
        sink += Sorting.mergeSort(s2);
    }

    /**
     * Runs Steps 4 to 8 and writes timing and comparison results as JSON.
     * Each Step 5 find batch repeats one existing record 1,000 times.
     * Sorting times average three runs; summary comparison counts come from run 3.
     *
     * @param args an optional output JSON path as the first argument; defaults to benchmark_results.json in the current directory
     * @throws IOException if the results file cannot be created or written
     * @throws IllegalStateException if correctness or sortedness verification fails
     */
    public static void main(String[] args) throws IOException {
        Locale.setDefault(Locale.US);
        runStep4Tests();
        warmUp();

        int[] sizes = new int[] { 100, 1000, 10000 };
        String[] structNames = new String[] { "Array", "Binary Search Tree", "Hash Map" };
        // [struct][sizeIdx][action: 0=add,1=find1000,2=remove100][run 0..2]
        double[][][][] dsTimes = new double[3][3][3][3];

        System.out.println("\n=== STEP 5: DATA STRUCTURE BENCHMARKS (3 RUNS EACH, MS) ===");
        for (int sIdx = 0; sIdx < sizes.length; sIdx++) {
            int n = sizes[sIdx];
            int bucketCount = (n == 100) ? 211 : (n == 1000) ? 2003 : 20011;
            for (int run = 0; run < 3; run++) {
                Book[] data = generateRandomBooks(n, 1000L + sIdx * 100L + run);
                // Find the same existing record 1,000 times, as required by Step 5.
                // Its insertion position is fixed at the middle of this shuffled input.
                int findKey = data[n / 2].getBookNumber();
                int[] removeKeys = new int[100];
                for (int i = 0; i < 100; i++) {
                    removeKeys[i] = data[(i * (n / 100)) % n].getBookNumber();
                }

                // 1. Array
                BookArray arr = new BookArray(n);
                long t0 = System.nanoTime();
                for (int i = 0; i < n; i++) arr.add(data[i]);
                long t1 = System.nanoTime();
                dsTimes[0][sIdx][0][run] = (t1 - t0) / 1_000_000.0;

                t0 = System.nanoTime();
                for (int i = 0; i < 1000; i++) {
                    Book b = arr.find(findKey);
                    if (b != null) sink += b.getBookNumber();
                }
                t1 = System.nanoTime();
                dsTimes[0][sIdx][1][run] = (t1 - t0) / 1_000_000.0;

                t0 = System.nanoTime();
                for (int i = 0; i < 100; i++) arr.remove(removeKeys[i]);
                t1 = System.nanoTime();
                dsTimes[0][sIdx][2][run] = (t1 - t0) / 1_000_000.0;

                // 2. Binary Search Tree
                BookBST bst = new BookBST();
                t0 = System.nanoTime();
                for (int i = 0; i < n; i++) bst.add(data[i]);
                t1 = System.nanoTime();
                dsTimes[1][sIdx][0][run] = (t1 - t0) / 1_000_000.0;

                t0 = System.nanoTime();
                for (int i = 0; i < 1000; i++) {
                    Book b = bst.find(findKey);
                    if (b != null) sink += b.getBookNumber();
                }
                t1 = System.nanoTime();
                dsTimes[1][sIdx][1][run] = (t1 - t0) / 1_000_000.0;

                t0 = System.nanoTime();
                for (int i = 0; i < 100; i++) bst.remove(removeKeys[i]);
                t1 = System.nanoTime();
                dsTimes[1][sIdx][2][run] = (t1 - t0) / 1_000_000.0;

                // 3. Hash Map
                BookHashMap map = new BookHashMap(bucketCount);
                t0 = System.nanoTime();
                for (int i = 0; i < n; i++) map.add(data[i]);
                t1 = System.nanoTime();
                dsTimes[2][sIdx][0][run] = (t1 - t0) / 1_000_000.0;

                t0 = System.nanoTime();
                for (int i = 0; i < 1000; i++) {
                    Book b = map.find(findKey);
                    if (b != null) sink += b.getBookNumber();
                }
                t1 = System.nanoTime();
                dsTimes[2][sIdx][1][run] = (t1 - t0) / 1_000_000.0;

                t0 = System.nanoTime();
                for (int i = 0; i < 100; i++) map.remove(removeKeys[i]);
                t1 = System.nanoTime();
                dsTimes[2][sIdx][2][run] = (t1 - t0) / 1_000_000.0;
            }
        }

        for (int st = 0; st < 3; st++) {
            for (int sIdx = 0; sIdx < 3; sIdx++) {
                double avgAdd = (dsTimes[st][sIdx][0][0] + dsTimes[st][sIdx][0][1] + dsTimes[st][sIdx][0][2]) / 3.0;
                double avgFind = (dsTimes[st][sIdx][1][0] + dsTimes[st][sIdx][1][1] + dsTimes[st][sIdx][1][2]) / 3.0;
                double avgRem = (dsTimes[st][sIdx][2][0] + dsTimes[st][sIdx][2][1] + dsTimes[st][sIdx][2][2]) / 3.0;
                System.out.printf("  %-18s N=%-5d | Add=%.4f ms | Find(x1000)=%.4f ms | Remove(x100)=%.4f ms%n",
                    structNames[st], sizes[sIdx], avgAdd, avgFind, avgRem);
            }
        }

        // STEP 6: Deliberate Break Tests
        System.out.println("\n=== STEP 6: DELIBERATE BREAK TESTS ===");
        BookArray smallArray = new BookArray(100);
        Book[] b101 = generateSortedBooks(101);
        int addedCount = 0;
        for (int i = 0; i < 100; i++) {
            if (smallArray.add(b101[i])) addedCount++;
        }
        boolean overflowAdded = smallArray.add(b101[100]);
        System.out.println("  Array Break Test (capacity 100, adding 101st): added=" + addedCount + ", 101st succeeded=" + overflowAdded);

        BookBST randomBst = new BookBST();
        Book[] rand10k = generateRandomBooks(10000, 42L);
        for (Book b : rand10k) randomBst.add(b);
        int normalBstHeight = randomBst.getHeight();
        long bt0 = System.nanoTime();
        for (int i = 0; i < 1000; i++) {
            Book b = randomBst.find(rand10k[(i * 7) % 10000].getBookNumber());
            if (b != null) sink += b.getBookNumber();
        }
        double normalBstFindMs = (System.nanoTime() - bt0) / 1_000_000.0;

        BookBST skewedBst = new BookBST();
        Book[] sorted10k = generateSortedBooks(10000);
        for (Book b : sorted10k) skewedBst.add(b);
        int skewedBstHeight = skewedBst.getHeight();
        bt0 = System.nanoTime();
        for (int i = 0; i < 1000; i++) {
            // Use the identical target-key sequence in the normal and skewed trees.
            Book b = skewedBst.find(rand10k[(i * 7) % 10000].getBookNumber());
            if (b != null) sink += b.getBookNumber();
        }
        double skewedBstFindMs = (System.nanoTime() - bt0) / 1_000_000.0;
        System.out.printf("  BST Break Test (10,000 sorted keys): normal height=%d (find=%.4f ms) vs skewed height=%d (find=%.4f ms)%n",
            normalBstHeight, normalBstFindMs, skewedBstHeight, skewedBstFindMs);

        BookHashMap normalMap = new BookHashMap(20011);
        for (Book b : rand10k) normalMap.add(b);
        int normalMaxChain = normalMap.getMaxChainLength();
        bt0 = System.nanoTime();
        for (int i = 0; i < 1000; i++) {
            Book b = normalMap.find(rand10k[(i * 7) % 10000].getBookNumber());
            if (b != null) sink += b.getBookNumber();
        }
        double normalMapFindMs = (System.nanoTime() - bt0) / 1_000_000.0;

        BookHashMap collisionMap = new BookHashMap(20011);
        int[] collisionKeys = new int[10000];
        for (int i = 0; i < 10000; i++) {
            collisionKeys[i] = (i + 1) * 20011;
            collisionMap.add(new Book(collisionKeys[i], "Collision Book " + i, 2024));
        }
        int collisionMaxChain = collisionMap.getMaxChainLength();
        bt0 = System.nanoTime();
        for (int i = 0; i < 1000; i++) {
            Book b = collisionMap.find(collisionKeys[i * 10]);
            if (b != null) sink += b.getBookNumber();
        }
        double collisionMapFindMs = (System.nanoTime() - bt0) / 1_000_000.0;
        System.out.printf("  HashMap Break Test (10,000 colliding keys): normal maxChain=%d (find=%.4f ms) vs collision maxChain=%d (find=%.4f ms)%n",
            normalMaxChain, normalMapFindMs, collisionMaxChain, collisionMapFindMs);

        // STEP 7: Searching Comparisons
        System.out.println("\n=== STEP 7: SEARCHING COMPARISON COUNTS ===");
        // [sizeIdx][case: 0=first,1=middle,2=last,3=missing][0=linear,1=binary]
        int[][][] searchComps = new int[3][4][2];
        for (int sIdx = 0; sIdx < sizes.length; sIdx++) {
            int n = sizes[sIdx];
            Book[] sorted = generateSortedBooks(n);
            boolean sortedOk = Searching.isSorted(sorted);
            if (!sortedOk) throw new RuntimeException("Expected sorted array!");

            int[] targets = new int[] {
                sorted[0].getBookNumber(),
                sorted[n / 2].getBookNumber(),
                sorted[n - 1].getBookNumber(),
                99999999
            };
            String[] caseNames = new String[] { "First", "Middle", "Last", "Not Found" };
            for (int c = 0; c < 4; c++) {
                Searching.SearchResult lr = Searching.linearSearch(sorted, targets[c]);
                Searching.SearchResult br = Searching.binarySearch(sorted, targets[c]);
                searchComps[sIdx][c][0] = lr.comparisons;
                searchComps[sIdx][c][1] = br.comparisons;
                System.out.printf("  N=%-5d %-9s | Linear=%-5d | Binary=%-3d (idx L=%d, B=%d)%n",
                    n, caseNames[c], lr.comparisons, br.comparisons, lr.index, br.index);
            }
        }

        // STEP 8: Sorting Race (Insertion Sort vs Merge Sort)
        System.out.println("\n=== STEP 8: SORTING RACE (INSERTION SORT VS MERGE SORT) ===");
        // [algo: 0=simple,1=fast][order: 0=random,1=sorted,2=reverse][sizeIdx]
        double[][][] sortAvgMs = new double[2][3][3];
        long[][][] sortComps = new long[2][3][3];
        boolean[][][] sortVerified = new boolean[2][3][3];
        double[][][][] sortRunMs = new double[2][3][3][3];
        long[][][][] sortRunComps = new long[2][3][3][3];
        String[] orderNames = new String[] { "Random", "Sorted", "Reverse" };

        for (int sIdx = 0; sIdx < sizes.length; sIdx++) {
            int n = sizes[sIdx];
            for (int ord = 0; ord < 3; ord++) {
                double sumSimple = 0;
                double sumFast = 0;
                long cSimple = 0;
                long cFast = 0;
                boolean vSimple = true;
                boolean vFast = true;

                for (int run = 0; run < 3; run++) {
                    Book[] base = (ord == 0) ? generateRandomBooks(n, 5000L + sIdx * 10L + run)
                                : (ord == 1) ? generateSortedBooks(n)
                                : generateReverseBooks(n);

                    Book[] a1 = copyBooks(base);
                    long t0 = System.nanoTime();
                    cSimple = Sorting.insertionSort(a1);
                    long t1 = System.nanoTime();
                    sumSimple += (t1 - t0) / 1_000_000.0;
                    sortRunMs[0][ord][sIdx][run] = (t1 - t0) / 1_000_000.0;
                    sortRunComps[0][ord][sIdx][run] = cSimple;
                    vSimple = vSimple && Sorting.isSorted(a1);

                    Book[] a2 = copyBooks(base);
                    t0 = System.nanoTime();
                    cFast = Sorting.mergeSort(a2);
                    t1 = System.nanoTime();
                    sumFast += (t1 - t0) / 1_000_000.0;
                    sortRunMs[1][ord][sIdx][run] = (t1 - t0) / 1_000_000.0;
                    sortRunComps[1][ord][sIdx][run] = cFast;
                    vFast = vFast && Sorting.isSorted(a2);
                }
                sortAvgMs[0][ord][sIdx] = sumSimple / 3.0;
                sortAvgMs[1][ord][sIdx] = sumFast / 3.0;
                sortComps[0][ord][sIdx] = cSimple;
                sortComps[1][ord][sIdx] = cFast;
                sortVerified[0][ord][sIdx] = vSimple;
                sortVerified[1][ord][sIdx] = vFast;
                if (!vSimple || !vFast) {
                    throw new IllegalStateException("Sorting verification failed.");
                }

                System.out.printf("  N=%-5d %-7s | Insertion: %.4f ms (%d comps, ok=%b) | Merge: %.4f ms (%d comps, ok=%b)%n",
                    n, orderNames[ord],
                    sortAvgMs[0][ord][sIdx], cSimple, vSimple,
                    sortAvgMs[1][ord][sIdx], cFast, vFast);
            }
        }

        // Write JSON results file for report, Excel, charts, and slides
        String outputPath = args.length > 0 ? args[0] : "benchmark_results.json";
        try (PrintWriter out = new PrintWriter(new FileWriter(outputPath))) {
            out.println("{");
            out.println("  \"group\": 1,");
            out.println("  \"organisation\": \"Riverside Library\",");
            out.println("  \"structures\": [\"Array\", \"Binary Search Tree\", \"Hash Map\"],");
            out.println("  \"simpleSort\": \"Insertion Sort\",");
            out.println("  \"fastSort\": \"Merge Sort\",");
            out.println("  \"sizes\": [100, 1000, 10000],");
            out.println("  \"method\": \"Step 5 repeats one existing middle-insertion record 1000 times per run; three runs. Search counters count inspected records after one upfront order check. Sorting counts shown in the summary are from run 3; all runs are included below.\",");
            out.println("  \"dsTimings\": {");
            for (int st = 0; st < 3; st++) {
                out.printf("    \"%s\": {%n", structNames[st]);
                String[] acts = new String[] { "add", "find1000", "remove100" };
                for (int a = 0; a < 3; a++) {
                    out.printf("      \"%s\": {", acts[a]);
                    for (int sIdx = 0; sIdx < 3; sIdx++) {
                        double r1 = dsTimes[st][sIdx][a][0];
                        double r2 = dsTimes[st][sIdx][a][1];
                        double r3 = dsTimes[st][sIdx][a][2];
                        double avg = (r1 + r2 + r3) / 3.0;
                        out.printf("\"%d\": {\"runs\": [%.4f, %.4f, %.4f], \"avg\": %.4f}%s",
                            sizes[sIdx], r1, r2, r3, avg, (sIdx < 2 ? ", " : ""));
                    }
                    out.println("}" + (a < 2 ? "," : ""));
                }
                out.println("    }" + (st < 2 ? "," : ""));
            }
            out.println("  },");
            out.println("  \"breakTests\": {");
            out.printf("    \"arrayCapacity\": 100, \"arrayAdded\": %d, \"array101stSucceeded\": %b,%n", addedCount, overflowAdded);
            out.printf("    \"bstNormalHeight\": %d, \"bstNormalFindMs\": %.4f, \"bstSkewedHeight\": %d, \"bstSkewedFindMs\": %.4f,%n",
                normalBstHeight, normalBstFindMs, skewedBstHeight, skewedBstFindMs);
            out.printf("    \"hashNormalMaxChain\": %d, \"hashNormalFindMs\": %.4f, \"hashCollisionMaxChain\": %d, \"hashCollisionFindMs\": %.4f%n",
                normalMaxChain, normalMapFindMs, collisionMaxChain, collisionMapFindMs);
            out.println("  },");
            out.println("  \"searching\": {");
            String[] caseKeys = new String[] { "first", "middle", "last", "not_found" };
            for (int sIdx = 0; sIdx < 3; sIdx++) {
                out.printf("    \"%d\": {", sizes[sIdx]);
                for (int c = 0; c < 4; c++) {
                    out.printf("\"%s\": {\"linear\": %d, \"binary\": %d}%s",
                        caseKeys[c], searchComps[sIdx][c][0], searchComps[sIdx][c][1], (c < 3 ? ", " : ""));
                }
                out.println("}" + (sIdx < 2 ? "," : ""));
            }
            out.println("  },");
            out.println("  \"sorting\": {");
            String[] algoKeys = new String[] { "Insertion Sort", "Merge Sort" };
            for (int al = 0; al < 2; al++) {
                out.printf("    \"%s\": {%n", algoKeys[al]);
                for (int ord = 0; ord < 3; ord++) {
                    out.printf("      \"%s\": {", orderNames[ord].toLowerCase());
                    for (int sIdx = 0; sIdx < 3; sIdx++) {
                        out.printf("\"%d\": {\"avgMs\": %.4f, \"comparisons\": %d, \"runsMs\": [%.4f, %.4f, %.4f], \"runComparisons\": [%d, %d, %d], \"verified\": %b}%s",
                            sizes[sIdx], sortAvgMs[al][ord][sIdx], sortComps[al][ord][sIdx],
                            sortRunMs[al][ord][sIdx][0], sortRunMs[al][ord][sIdx][1], sortRunMs[al][ord][sIdx][2],
                            sortRunComps[al][ord][sIdx][0], sortRunComps[al][ord][sIdx][1], sortRunComps[al][ord][sIdx][2],
                            sortVerified[al][ord][sIdx],
                            (sIdx < 2 ? ", " : ""));
                    }
                    out.println("}" + (ord < 2 ? "," : ""));
                }
                out.println("    }" + (al < 1 ? "," : ""));
            }
            out.println("  }");
            out.println("}");
        }
        System.out.println("\nSaved " + outputPath + " successfully. Checksum=" + sink);
    }
}
