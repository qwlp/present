// Authors: Member 2 (Structure Builder 1), Member 1 (Team Lead)
// Group 1: Riverside Library
// Data Structure 1: Fixed-capacity Array built from scratch.

public class BookArray {
    private Book[] items;
    private int size;

    // Initializes the array storage with the given maximum capacity.
    public BookArray(int capacity) {
        this.items = new Book[capacity];
        this.size = 0;
    }

    // Adds a book record to the end of the array if space is available.
    public boolean add(Book book) {
        if (size >= items.length) {
            return false;
        }
        items[size] = book;
        size++;
        return true;
    }

    // Removes the book matching the given book number and shifts later elements left.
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

    // Searches sequentially through the array to find a book by its book number.
    public Book find(int bookNumber) {
        for (int i = 0; i < size; i++) {
            if (items[i].getBookNumber() == bookNumber) {
                return items[i];
            }
        }
        return null;
    }

    // Displays all book records currently stored in the array.
    public void display() {
        if (size == 0) {
            System.out.println("  [Array is empty]");
            return;
        }
        for (int i = 0; i < size; i++) {
            System.out.println("  " + items[i]);
        }
    }

    // Returns the current number of stored book records.
    public int getSize() {
        return size;
    }

    // Returns the maximum capacity of this fixed array.
    public int getCapacity() {
        return items.length;
    }
}
