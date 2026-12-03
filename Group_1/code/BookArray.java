// Authors: Sokpiseth Thin
// Group 1: Riverside Library
// Data Structure 1: Fixed-capacity Array built from scratch.

/**
 * A fixed-capacity array of books in insertion order. Duplicate numbers are not replaced.
 *
 * @author Sokpiseth Thin
 */
public class BookArray {
    /** The fixed storage; used entries occupy the prefix ending at {@code size}. */
    private Book[] items;

    /** The number of occupied entries. */
    private int size;

    /**
     * Creates empty storage with the given capacity.
     *
     * @param capacity the maximum number of books; zero creates an array that is always full
     * @throws NegativeArraySizeException if the capacity is negative
     */
    public BookArray(int capacity) {
        this.items = new Book[capacity];
        this.size = 0;
    }

    /**
     * Appends a book when capacity is available; this takes O(1) time.
     *
     * @param book the non-null book to append
     * @return {@code true} if appended, or {@code false} if the array is full
     */
    public boolean add(Book book) {
        if (size >= items.length) {
            return false;
        }
        items[size] = book;
        size++;
        return true;
    }

    /**
     * Removes the first matching book and shifts later records left in O(n) time.
     *
     * @param bookNumber the book number to remove
     * @return {@code true} if a book was removed, or {@code false} if absent
     */
    public boolean remove(int bookNumber) {
        for (int i = 0; i < size; i++) {
            if (items[i].getBookNumber() == bookNumber) {
                for (int j = i; j < size - 1; j++) {
                    items[j] = items[j + 1];
                }
                items[size - 1] = null;
                size--;
                return true;
            }
        }
        return false;
    }

    /**
     * Finds the first matching book using an O(n) sequential scan.
     *
     * @param bookNumber the book number to locate
     * @return the matching book, or {@code null} if absent
     */
    public Book find(int bookNumber) {
        for (int i = 0; i < size; i++) {
            if (items[i].getBookNumber() == bookNumber) {
                return items[i];
            }
        }
        return null;
    }

    /**
     * Prints stored books in insertion order, or an empty-array message.
     */
    public void display() {
        if (size == 0) {
            System.out.println("  [Array is empty]");
            return;
        }
        for (int i = 0; i < size; i++) {
            System.out.println("  " + items[i]);
        }
    }

    /**
     * Returns the number of stored books.
     *
     * @return the current size
     */
    public int getSize() {
        return size;
    }

    /**
     * Returns the fixed maximum number of stored books.
     *
     * @return the array capacity
     */
    public int getCapacity() {
        return items.length;
    }
}
