import java.util.Arrays;
import java.util.Comparator;

/** Small debugger demo using the group's real implementations. Run with javac -g. */
public class Demo {
    public static void main(String[] args) {
        Book[] books = books(105, 102, 108, 101, 110, 104, 107, 103, 109, 106);
        structures(books);
        searching(books);
        sorting(books);
        timSort();
        limits(books);
        System.out.println("\nAll demo checks passed.");
    }

    private static void structures(Book[] books) {
        BookArray array = new BookArray(10);
        BookBST bst = new BookBST();
        BookHashMap hash = new BookHashMap(11);
        for (Book book : books) {
            array.add(book);
            bst.add(book);
            hash.add(book);
        }
        checkpoint("1. Structures loaded"); // Inspect items, root and buckets in this frame.
        Book arrayFound = array.find(104);
        Book bstFound = bst.find(104);
        Book hashFound = hash.find(104);
        check(arrayFound == books[5] && bstFound == arrayFound && hashFound == arrayFound);
        check(array.find(999) == null && bst.find(999) == null && hash.find(999) == null);
        System.out.println("Found: " + arrayFound + "; missing #999: null");
        System.out.println("Array catalogue:"); array.display();
        System.out.println("BST catalogue (sorted):"); bst.display();
        System.out.println("Hash Map catalogue (bucket order):"); hash.display();
        boolean arrayRemoved = array.remove(105);
        boolean bstRemoved = bst.remove(105); // Root has two children: watch the successor.
        boolean hashRemoved = hash.remove(105);
        check(arrayRemoved && bstRemoved && hashRemoved);
        check(array.getSize() == 9 && bst.getSize() == 9 && hash.getSize() == 9);
        check(array.find(105) == null && bst.find(105) == null && hash.find(105) == null);
        checkpoint("1. Book #105 removed"); // Watch array shifts and BST root replacement.
    }

    private static void searching(Book[] books) {
        boolean unsortedRejected = false;
        try { Searching.binarySearch(books, 104); }
        catch (IllegalStateException expected) { unsortedRejected = true; }
        check(unsortedRejected);
        Book[] sorted = books.clone();
        Sorting.mergeSort(sorted);
        for (int target : new int[] {101, 106, 110, 999}) { // First, middle, last, missing.
            Searching.SearchResult linear = Searching.linearSearch(sorted, target);
            Searching.SearchResult binary = Searching.binarySearch(sorted, target);
            check(linear.index == binary.index);
            check(linear.index == (target == 999 ? -1 : target - 101));
            checkpoint("2. Search result"); // Inspect target, index and comparisons.
            System.out.printf("#%d: index=%d; linear=%d, binary=%d comparisons%n",
                    target, binary.index, linear.comparisons, binary.comparisons);
        }
    }

    private static void sorting(Book[] books) {
        Book[] sorted = books.clone();
        Sorting.mergeSort(sorted);
        Book[] reverse = sorted.clone();
        for (int i = 0; i < reverse.length / 2; i++) {
            Book temp = reverse[i]; reverse[i] = reverse[reverse.length - 1 - i];
            reverse[reverse.length - 1 - i] = temp;
        }
        Book[][] inputs = {books, sorted, reverse};
        String[] orders = {"Mixed", "Sorted", "Reverse"};
        for (int i = 0; i < inputs.length; i++) {
            String order = orders[i];
            Book[] insertion = inputs[i].clone();
            Book[] merge = inputs[i].clone();
            long insertionComparisons = Sorting.insertionSort(insertion);
            long mergeComparisons = Sorting.mergeSort(merge);
            check(Sorting.isSorted(insertion) && Sorting.isSorted(merge));
            check(Arrays.equals(insertion, sorted) && Arrays.equals(merge, sorted));
            checkpoint("3. Sort complete"); // Same input; compare arrays and comparison counts.
            System.out.printf("%s: insertion=%d, merge=%d comparisons%n",
                    order, insertionComparisons, mergeComparisons);
        }
    }

    private static void timSort() {
        Book[] runs = new Book[64]; // Same four runs shown in the presentation.
        for (int i = 0; i < 16; i++) {
            runs[i] = book(33 + i); runs[16 + i] = book(16 - i);
            runs[32 + i] = book(49 + i); runs[48 + i] = book(17 + i);
        }
        long[] comparisons = {0};
        Comparator<Book> byNumber = (left, right) -> {
            comparisons[0]++;
            return Integer.compare(left.getBookNumber(), right.getBookNumber());
        };
        checkpoint("4. TimSort input"); // Step into Arrays.sort with JDK sources attached.
        Arrays.sort(runs, byNumber); // JDK object-array TimSort, not our custom implementation.
        check(Sorting.isSorted(runs));
        for (int i = 0; i < runs.length; i++) check(runs[i].getBookNumber() == i + 1);
        checkpoint("4. TimSort output");
        System.out.println("64 books sorted by JDK TimSort; comparisons=" + comparisons[0]);
        Book[] arrivals = {
            new Book(1, "A", 2021), new Book(2, "B", 2020), new Book(3, "C", 2021),
            new Book(4, "D", 2019), new Book(5, "E", 2020), new Book(6, "F", 2021),
            new Book(7, "G", 2019), new Book(8, "H", 2020)
        };
        Book[] byYear = arrivals.clone();
        Arrays.sort(byYear, Comparator.comparingInt(Book::getYear));
        String stableOrder = "";
        for (Book book : byYear) stableOrder += book.getTitle();
        check(stableOrder.equals("DGBEHACF"));
        checkpoint("4. Stable year order"); // B, E, H still have their original relative order.
        System.out.println("Stable order by year: " + stableOrder);
    }

    private static void limits(Book[] books) {
        BookArray small = new BookArray(2);
        small.add(books[0]); small.add(books[1]);
        boolean overflowRejected = !small.add(books[2]);
        BookBST normal = new BookBST(), skewed = new BookBST();
        BookHashMap normalHash = new BookHashMap(31), collisions = new BookHashMap(3);
        for (int i = 0; i < 10; i++) {
            normal.add(books[i]); skewed.add(book(101 + i));
            normalHash.add(books[i]); collisions.add(book(1 + 3 * i));
        }
        int normalHeight = normal.getHeight(), skewedHeight = skewed.getHeight();
        int normalChain = normalHash.getMaxChainLength(), collisionChain = collisions.getMaxChainLength();
        check(overflowRejected && small.getSize() == 2);
        check(normalHeight < skewedHeight && skewedHeight == 10);
        check(normalChain == 1 && collisionChain == 10);
        check(collisions.find(1) != null && collisions.find(999) == null);
        checkpoint("5. Capacity, skew and collisions");
        System.out.printf("Overflow rejected: %s; BST heights: %d/%d; chains: %d/%d%n",
                overflowRejected, normalHeight, skewedHeight, normalChain, collisionChain);
    }

    private static Book book(int id) { return new Book(id, "Book " + id, 2020); }
    private static Book[] books(int... ids) {
        Book[] result = new Book[ids.length];
        for (int i = 0; i < ids.length; i++) result[i] = book(ids[i]);
        return result;
    }
    private static void checkpoint(String stage) { // Set ONE method breakpoint here.
        System.out.println("\n" + stage);
    }
    private static void check(boolean passed) {
        if (!passed) throw new AssertionError("Demo check failed");
    }
}
