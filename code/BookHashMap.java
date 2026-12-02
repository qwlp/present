// Authors: Member 2 (Structure Builder 1), Member 3 (Structure Builder 2)
// Group 1: Riverside Library
// Data Structure 3: Separate-Chaining Hash Map built from scratch.

public class BookHashMap {
    private static class Entry {
        int key;
        Book value;
        Entry next;

        Entry(int key, Book value) {
            this.key = key;
            this.value = value;
        }
    }

    private Entry[] buckets;
    private int size;

    // Initializes the hash map with a fixed number of bucket slots.
    public BookHashMap(int bucketCount) {
        this.buckets = new Entry[bucketCount];
        this.size = 0;
    }

    private int hash(int key) {
        int h = key % buckets.length;
        return (h < 0) ? h + buckets.length : h;
    }

    // Inserts or updates a book record in the bucket computed from its book number.
    public boolean add(Book book) {
        int key = book.getBookNumber();
        int idx = hash(key);
        Entry current = buckets[idx];
        while (current != null) {
            if (current.key == key) {
                current.value = book;
                return true;
            }
            current = current.next;
        }
        Entry newEntry = new Entry(key, book);
        newEntry.next = buckets[idx];
        buckets[idx] = newEntry;
        size++;
        return true;
    }

    // Removes the book matching the given book number from its hash bucket chain.
    public boolean remove(int bookNumber) {
        int idx = hash(bookNumber);
        Entry current = buckets[idx];
        Entry prev = null;
        while (current != null) {
            if (current.key == bookNumber) {
                if (prev == null) {
                    buckets[idx] = current.next;
                } else {
                    prev.next = current.next;
                }
                size--;
                return true;
            }
            prev = current;
            current = current.next;
        }
        return false;
    }

    // Finds a book by hashing its book number and scanning only that bucket chain.
    public Book find(int bookNumber) {
        int idx = hash(bookNumber);
        Entry current = buckets[idx];
        while (current != null) {
            if (current.key == bookNumber) {
                return current.value;
            }
            current = current.next;
        }
        return null;
    }

    // Displays all book records stored across every non-empty bucket in the hash map.
    public void display() {
        if (size == 0) {
            System.out.println("  [HashMap is empty]");
            return;
        }
        for (int i = 0; i < buckets.length; i++) {
            Entry current = buckets[i];
            while (current != null) {
                System.out.println("  " + current.value);
                current = current.next;
            }
        }
    }

    // Returns the longest chain length across all buckets to inspect collision clustering.
    public int getMaxChainLength() {
        int maxLen = 0;
        for (int i = 0; i < buckets.length; i++) {
            int len = 0;
            Entry current = buckets[i];
            while (current != null) {
                len++;
                current = current.next;
            }
            if (len > maxLen) {
                maxLen = len;
            }
        }
        return maxLen;
    }

    // Returns the number of bucket slots allocated in the internal table.
    public int getBucketCount() {
        return buckets.length;
    }

    // Returns the current number of stored book records.
    public int getSize() {
        return size;
    }
}
