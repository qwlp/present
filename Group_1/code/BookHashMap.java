// Authors: Panya Phal
// Group 1: Riverside Library
// Data Structure 3: Separate-Chaining Hash Map built from scratch.

/**
 * A fixed-bucket hash map of books using separate chaining.
 * Operations average O(1) with a suitable key distribution and load factor;
 * a chain of colliding keys can make an operation O(n).
 *
 * @author Panya Phal
 */
public class BookHashMap {
    /**
     * An entry in a singly linked collision chain.
     */
    private static class Entry {
        /** The identifying book number. */
        int key;

        /** The book associated with this key. */
        Book value;

        /** The next entry in the collision chain, or {@code null}. */
        Entry next;

        /**
         * Creates an entry containing a key and its book.
         *
         * @param key the identifying book number
         * @param value the book stored for this key
         */
        Entry(int key, Book value) {
            this.key = key;
            this.value = value;
        }
    }

    /** The bucket array; each slot references the head of a chain. */
    private Entry[] buckets;

    /** The number of stored entries. */
    private int size;

    /**
     * Creates an empty hash map with a fixed number of buckets.
     *
     * @param bucketCount a positive number of buckets; zero makes key operations unusable
     * @throws NegativeArraySizeException if the bucket count is negative
     */
    public BookHashMap(int bucketCount) {
        this.buckets = new Entry[bucketCount];
        this.size = 0;
    }

    /**
     * Maps a signed book number to a non-negative bucket index.
     *
     * @param key the book number to hash
     * @return an index within the bucket array
     * @throws ArithmeticException if the map has zero buckets
     */
    private int hash(int key) {
        int h = key % buckets.length;
        return (h < 0) ? h + buckets.length : h;
    }

    /**
     * Inserts a book or replaces the record with the same book number.
     *
     * @param book the non-null book to store
     * @return {@code true} after insertion or replacement
     */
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

    /**
     * Unlinks the entry matching the given book number.
     *
     * @param bookNumber the book number to remove
     * @return {@code true} if removed, or {@code false} if absent
     */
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

    /**
     * Hashes a book number and scans its bucket chain for a match.
     *
     * @param bookNumber the book number to locate
     * @return the matching book, or {@code null} if absent
     */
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

    /**
     * Prints books by bucket and chain order, or an empty-map message.
     * The output is not guaranteed to be sorted by book number.
     */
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

    /**
     * Scans all buckets to find the longest collision chain.
     *
     * @return the longest chain length, or zero if empty
     */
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

    /**
     * Returns the fixed number of allocated buckets.
     *
     * @return the bucket count
     */
    public int getBucketCount() {
        return buckets.length;
    }

    /**
     * Returns the number of distinct book numbers stored.
     *
     * @return the current entry count
     */
    public int getSize() {
        return size;
    }
}
