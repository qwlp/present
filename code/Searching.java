// Authors: Member 4 (Algorithm Builder), Member 5 (Tester and Record Keeper)
// Group 1: Riverside Library
// Searching algorithms built from scratch with comparison counters.

public class Searching {

    public static class SearchResult {
        public final int index;
        public final int comparisons;

        public SearchResult(int index, int comparisons) {
            this.index = index;
            this.comparisons = comparisons;
        }
    }

    // Verifies that an array of books is sorted in ascending order by book number.
    public static boolean isSorted(Book[] arr) {
        for (int i = 1; i < arr.length; i++) {
            if (arr[i - 1].getBookNumber() > arr[i].getBookNumber()) {
                return false;
            }
        }
        return true;
    }

    // Scans each book in order from start to end and counts every key comparison.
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

    // Halves the search range in a sorted book array and counts every key comparison.
    public static SearchResult binarySearch(Book[] arr, int targetBookNumber) {
        if (!isSorted(arr)) {
            throw new IllegalStateException("Array must be sorted before running binary search.");
        }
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
