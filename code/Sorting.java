// Authors: Phirom Sean
// Group 1: Riverside Library
// Sorting algorithms built from scratch: Insertion Sort (simple) and Merge Sort (faster).

/**
 * Insertion Sort and Merge Sort for book arrays, with key-comparison counters.
 * Both algorithms sort in non-decreasing book-number order.
 *
 * @author Phirom Sean
 */
public class Sorting {
    /**
     * Creates an instance; the experiment operations are available as static methods.
     */
    public Sorting() {
    }

    /**
     * Checks non-decreasing book-number order in O(n) time.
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
     * Sorts books in place with stable Insertion Sort.
     * Best-case time is O(n), worst-case time is O(n squared), and auxiliary space is O(1).
     *
     * @param arr the non-null array of non-null books to sort
     * @return the number of book-number comparisons made
     */
    public static long insertionSort(Book[] arr) {
        long comparisons = 0;
        for (int i = 1; i < arr.length; i++) {
            Book key = arr[i];
            int j = i - 1;
            while (j >= 0) {
                comparisons++;
                if (arr[j].getBookNumber() > key.getBookNumber()) {
                    arr[j + 1] = arr[j];
                    j--;
                } else {
                    break;
                }
            }
            arr[j + 1] = key;
        }
        return comparisons;
    }

    /**
     * Sorts books with stable Merge Sort in O(n log n) time.
     * Uses an O(n) temporary array; the supplied array receives the sorted order.
     *
     * @param arr the non-null array of non-null books to sort
     * @return the number of book-number comparisons made
     */
    public static long mergeSort(Book[] arr) {
        if (arr.length <= 1) {
            return 0;
        }
        Book[] temp = new Book[arr.length];
        return mergeSortHelper(arr, temp, 0, arr.length - 1);
    }

    /**
     * Recursively sorts an inclusive range and counts its key comparisons.
     *
     * @param arr the array being sorted
     * @param temp the shared temporary array, with the same length as arr
     * @param left the first index in the range
     * @param right the last index in the range
     * @return the comparisons made while sorting this range
     */
    private static long mergeSortHelper(Book[] arr, Book[] temp, int left, int right) {
        if (left >= right) {
            return 0;
        }
        int mid = left + (right - left) / 2;
        long comparisons = 0;
        comparisons += mergeSortHelper(arr, temp, left, mid);
        comparisons += mergeSortHelper(arr, temp, mid + 1, right);
        comparisons += merge(arr, temp, left, mid, right);
        return comparisons;
    }

    /**
     * Merges two adjacent sorted ranges and copies the result into the source array.
     *
     * @param arr the source array receiving the merged order
     * @param temp the shared temporary array
     * @param left the first index of the left range
     * @param mid the last index of the left range
     * @param right the last index of the right range
     * @return the key comparisons made while merging
     */
    private static long merge(Book[] arr, Book[] temp, int left, int mid, int right) {
        long comparisons = 0;
        int i = left;
        int j = mid + 1;
        int k = left;

        while (i <= mid && j <= right) {
            comparisons++;
            if (arr[i].getBookNumber() <= arr[j].getBookNumber()) {
                temp[k++] = arr[i++];
            } else {
                temp[k++] = arr[j++];
            }
        }
        while (i <= mid) {
            temp[k++] = arr[i++];
        }
        while (j <= right) {
            temp[k++] = arr[j++];
        }
        for (int idx = left; idx <= right; idx++) {
            arr[idx] = temp[idx];
        }
        return comparisons;
    }
}
