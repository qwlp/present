// Authors: Sokpiseth Thin, Panya Phal, Phirom Sean
// Group 1: Riverside Library
// Short live debugger demonstration for data structures, searching, and sorting.

public class Demo {

    public static void main(String[] args) {

        Book[] books = {
            new Book(105, "The Quantum Shield", 2026),
            new Book(102, "Outprepared", 2025),
            new Book(108, "Outprepared II", 2026),
            new Book(101, "AI & Cybersecurity: Game Changer", 2025),
            new Book(104, "Red Team Ready", 2026)
        };

        // 1. Add books to our three structures.

        BookArray array = new BookArray(5);
        BookBST tree = new BookBST();
        BookHashMap map = new BookHashMap(3);

        for (Book book : books) {
            array.add(book);
            tree.add(book);
            map.add(book);
        }

        // 2. Find and remove books. Inspect these variables.

        Book arrayResult = array.find(104);
        Book treeResult = tree.find(104);
        Book mapResult = map.find(104);

        boolean arrayRemoved = array.remove(105);
        boolean treeRemoved = tree.remove(105);
        boolean mapRemoved = map.remove(105);

        // 3. Sort two copies of the same five books.

        Book[] insertionBooks = books.clone();
        Book[] mergeBooks = books.clone();

        long insertionCount = Sorting.insertionSort(insertionBooks);
        long mergeCount = Sorting.mergeSort(mergeBooks);

        // 4. Search the sorted books and compare the counts.

        Searching.SearchResult linear = Searching.linearSearch(mergeBooks, 108);
        Searching.SearchResult binary = Searching.binarySearch(mergeBooks, 108);

        System.out.println("Found: " + arrayResult);
        System.out.println("Sort comparisons: " + insertionCount + " / " + mergeCount);
        System.out.println("Search comparisons: " + linear.comparisons + " / " + binary.comparisons);
    }
}
