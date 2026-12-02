// Authors: Member 4 (Algorithm Builder), Member 1 (Team Lead)
// Group 1: Riverside Library
// Sorting algorithms built from scratch: Insertion Sort (simple) and Merge Sort (faster).

public class Sorting {

    // Verifies that an array of books is sorted in non-decreasing order by book number.
    public static boolean isSorted(Book[] arr) {
        for (int i = 1; i < arr.length; i++) {
            if (arr[i - 1].getBookNumber() > arr[i].getBookNumber()) {
                return false;
            }
        }
        return true;
    }

    // Sorts an array of books by book number using Insertion Sort and returns comparison count.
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

    // Sorts an array of books by book number using Merge Sort and returns comparison count.
    public static long mergeSort(Book[] arr) {
        if (arr.length <= 1) {
            return 0;
        }
        Book[] temp = new Book[arr.length];
        return mergeSortHelper(arr, temp, 0, arr.length - 1);
    }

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
