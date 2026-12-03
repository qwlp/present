// Authors: Phirom Sean
// Group 1: Riverside Library
// Searching algorithms built from scratch with comparison counters.

/**
 * Linear and binary searches over book arrays.
 * Search counters count inspected book records, rather than individual Java operators.
 *
 * @author Phirom Sean
 */
public class Searching {
    /**
     * Creates an instance; the experiment operations are available as static methods.
     */
    public Searching() {
    }

    /**
     * The matching array index and number of records inspected by a search.
     */
    public static class SearchResult {
        /** The matching array index, or -1 when the book was not found. */
        public final int index;

        /** The number of book records inspected during the search. */
        public final int comparisons;

        /**
         * Creates a search result.
         *
         * @param index the matching index, or -1 if no match was found
         * @param comparisons the number of book records inspected
         */
        public SearchResult(int index, int comparisons) {
            this.index = index;
            this.comparisons = comparisons;
        }
    }

    /**
     * Checks that book numbers are in non-decreasing order in O(n) time.
     *
     * @param arr the non-null array of non-null books to check
     * @return {@code true} if sorted, including an empty array
     */
    public static boolean isSorted(Book[] arr) {
        for (int i = 1; i < arr.length; i++) {
            if (arr[i - 1].getBookNumber() > arr[i].getBookNumber()) {
                return false;
            }
        }
        return true;
    }

    /**
     * Scans books from the start until a match is found; worst-case cost is O(n).
     *
     * @param arr the non-null array of non-null books to search
     * @param targetBookNumber the book number to locate
     * @return the matching index or -1, with the number of inspected records
     */
    public static SearchResult linearSearch(Book[] arr, int targetBookNumber) {
        int comparisons = 0;
        for (int i = 0; i < arr.length; i++) {
            comparisons++;
            if (arr[i].getBookNumber() == targetBookNumber) {
                return new SearchResult(i, comparisons);
            }
        }
        return new SearchResult(-1, comparisons);
    }

    /**
     * Searches an already-sorted array by repeatedly halving the candidate range.
     * The caller must validate non-decreasing book-number order once before
     * searching; this method does not check it. Each search takes O(log n) time.
     *
     * @param arr the non-null array of non-null books, sorted by book number
     * @param targetBookNumber the book number to locate
     * @return a matching index or -1, with the number of inspected records
     */
    public static SearchResult binarySearch(Book[] arr, int targetBookNumber) {
        int low = 0;
        int high = arr.length - 1;
        int comparisons = 0;

        while (low <= high) {
            int mid = low + (high - low) / 2;
            int midKey = arr[mid].getBookNumber();
            comparisons++;
            if (midKey == targetBookNumber) {
                return new SearchResult(mid, comparisons);
            } else if (midKey < targetBookNumber) {
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }
        return new SearchResult(-1, comparisons);
    }
}
