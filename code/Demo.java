import java.util.Arrays;


public class Demo {

    public static void main(String[] args) {

        Book[] sampleBooks = createBooks(
            105, 102, 108, 101, 110,
            104, 107, 103, 109, 106
        );


        // 1. Add, find, display and remove books.

        showStructures(sampleBooks);


        // 2. Compare Linear Search and Binary Search.

        showSearching(sampleBooks);


        // 3. Compare Insertion Sort and Merge Sort.

        showSorting(sampleBooks);


        // 4. Show what can go wrong with each structure.

        showArrayLimit(sampleBooks);

        showTreeLimit(sampleBooks);

        showHashCollisions(sampleBooks);


        System.out.println("\nAll demo checks passed.");
    }


    private static void showStructures(Book[] sampleBooks) {

        BookArray bookArray = new BookArray(10);

        BookBST bookTree = new BookBST();

        BookHashMap bookMap = new BookHashMap(11);


        for (Book book : sampleBooks) {

            bookArray.add(book);

            bookTree.add(book);

            bookMap.add(book);
        }


        checkpoint("1. Ten books added");


        Book foundInArray = bookArray.find(104);

        Book foundInTree = bookTree.find(104);

        Book foundInMap = bookMap.find(104);


        System.out.println("Found: " + foundInArray);

        check(foundInArray == sampleBooks[5]);
        check(foundInTree == foundInArray);
        check(foundInMap == foundInArray);


        Book missingInArray = bookArray.find(999);

        Book missingInTree = bookTree.find(999);

        Book missingInMap = bookMap.find(999);


        System.out.println("Missing #999: " + missingInArray);

        check(missingInArray == null);
        check(missingInTree == null);
        check(missingInMap == null);


        System.out.println("\nArray catalogue:");
        bookArray.display();

        System.out.println("\nBST catalogue (sorted):");
        bookTree.display();

        System.out.println("\nHash Map catalogue (bucket order):");
        bookMap.display();


        // Book #105 is the tree root and has two children.
        // Step into remove() to watch its successor replace it.

        boolean removedFromArray = bookArray.remove(105);

        boolean removedFromTree = bookTree.remove(105);

        boolean removedFromMap = bookMap.remove(105);


        checkpoint("1. Book #105 removed");


        check(removedFromArray);
        check(removedFromTree);
        check(removedFromMap);

        check(bookArray.getSize() == 9);
        check(bookTree.getSize() == 9);
        check(bookMap.getSize() == 9);

        check(bookArray.find(105) == null);
        check(bookTree.find(105) == null);
        check(bookMap.find(105) == null);
    }


    private static void showSearching(Book[] sampleBooks) {

        // Binary Search must reject an unsorted array.

        boolean unsortedInputRejected = false;

        try {

            Searching.binarySearch(sampleBooks, 104);

        } catch (IllegalStateException expected) {

            unsortedInputRejected = true;
        }

        check(unsortedInputRejected);


        // Sort a copy so both searches use the same book order.

        Book[] sortedBooks = sampleBooks.clone();

        Sorting.mergeSort(sortedBooks);


        // First book, middle book, last book, missing book.

        int[] targets = {101, 106, 110, 999};

        int[] expectedIndexes = {0, 5, 9, -1};


        for (int i = 0; i < targets.length; i++) {

            int target = targets[i];

            int expectedIndex = expectedIndexes[i];


            Searching.SearchResult linearResult =
                Searching.linearSearch(sortedBooks, target);

            Searching.SearchResult binaryResult =
                Searching.binarySearch(sortedBooks, target);


            checkpoint("2. Compare search results");


            System.out.println("Book number: " + target);
            System.out.println("Index: " + binaryResult.index);
            System.out.println("Linear comparisons: " + linearResult.comparisons);
            System.out.println("Binary comparisons: " + binaryResult.comparisons);


            check(linearResult.index == expectedIndex);
            check(binaryResult.index == expectedIndex);
        }
    }


    private static void showSorting(Book[] sampleBooks) {

        Book[] sortedBooks = createBooks(
            101, 102, 103, 104, 105,
            106, 107, 108, 109, 110
        );

        Book[] reverseBooks = createBooks(
            110, 109, 108, 107, 106,
            105, 104, 103, 102, 101
        );


        compareSorts("Mixed", sampleBooks);

        compareSorts("Sorted", sortedBooks);

        compareSorts("Reverse", reverseBooks);
    }


    private static void compareSorts(String inputOrder, Book[] books) {

        // Each algorithm gets its own copy of the same input.

        Book[] insertionBooks = books.clone();

        Book[] mergeBooks = books.clone();


        long insertionComparisons = Sorting.insertionSort(insertionBooks);

        long mergeComparisons = Sorting.mergeSort(mergeBooks);


        checkpoint("3. Compare sorted arrays");


        System.out.println("Input order: " + inputOrder);
        System.out.println("Insertion comparisons: " + insertionComparisons);
        System.out.println("Merge comparisons: " + mergeComparisons);


        checkSortedCopies(books, insertionBooks, mergeBooks);

    }


    private static void showArrayLimit(Book[] sampleBooks) {

        BookArray smallArray = new BookArray(2);

        smallArray.add(sampleBooks[0]);

        smallArray.add(sampleBooks[1]);


        // A third book cannot fit in an array with two slots.

        boolean thirdBookAdded = smallArray.add(sampleBooks[2]);

        int booksStored = smallArray.getSize();


        checkpoint("4. Array is full");


        System.out.println("Third book added: " + thirdBookAdded);
        System.out.println("Books stored: " + booksStored);

        check(thirdBookAdded == false);
        check(booksStored == 2);
    }


    private static void showTreeLimit(Book[] sampleBooks) {

        BookBST mixedTree = new BookBST();

        BookBST sortedTree = new BookBST();


        for (Book book : sampleBooks) {

            mixedTree.add(book);
        }


        for (int bookNumber = 101; bookNumber <= 110; bookNumber++) {

            Book book = createBook(bookNumber);

            sortedTree.add(book);
        }


        int mixedHeight = mixedTree.getHeight();

        int sortedHeight = sortedTree.getHeight();


        checkpoint("4. Sorted input makes a skewed tree");


        System.out.println("Mixed-input tree height: " + mixedHeight);
        System.out.println("Sorted-input tree height: " + sortedHeight);

        check(mixedHeight == 4);
        check(sortedHeight == 10);
    }


    private static void showHashCollisions(Book[] sampleBooks) {

        BookHashMap spreadMap = new BookHashMap(31);

        BookHashMap collisionMap = new BookHashMap(3);


        for (Book book : sampleBooks) {

            spreadMap.add(book);
        }


        // With three buckets, 1, 4, 7, ... all go into bucket 1.

        for (int i = 0; i < 10; i++) {

            int bookNumber = 1 + 3 * i;

            Book book = createBook(bookNumber);

            collisionMap.add(book);
        }


        int spreadChain = spreadMap.getMaxChainLength();

        int collisionChain = collisionMap.getMaxChainLength();


        checkpoint("4. Hash collisions create a long chain");


        System.out.println("Normal maximum chain: " + spreadChain);
        System.out.println("Collision maximum chain: " + collisionChain);

        check(spreadChain == 1);
        check(collisionChain == 10);

        check(collisionMap.find(1) != null);
        check(collisionMap.find(999) == null);
    }


    // Small helpers. Step over these during the presentation.

    private static Book createBook(int bookNumber) {

        return new Book(bookNumber, "Book " + bookNumber, 2020);
    }


    private static Book[] createBooks(int... bookNumbers) {

        Book[] books = new Book[bookNumbers.length];

        for (int i = 0; i < bookNumbers.length; i++) {

            books[i] = createBook(bookNumbers[i]);
        }

        return books;
    }


    // Set a breakpoint on the print line below.
    // Select the caller in the debugger to inspect its variables.

    private static void checkpoint(String stage) {

        System.out.println("\n" + stage);
    }


    private static void checkSortedCopies(
        Book[] originalBooks,
        Book[] insertionBooks,
        Book[] mergeBooks
    ) {

        // The demo uses book numbers 101 through 110.

        Book[] expectedBooks = new Book[originalBooks.length];

        for (Book book : originalBooks) {

            int correctIndex = book.getBookNumber() - 101;

            expectedBooks[correctIndex] = book;
        }


        check(Sorting.isSorted(insertionBooks));
        check(Sorting.isSorted(mergeBooks));

        check(Arrays.equals(insertionBooks, expectedBooks));
        check(Arrays.equals(mergeBooks, expectedBooks));
    }


    private static void check(boolean passed) {

        if (passed == false) {

            throw new AssertionError("Demo check failed");
        }
    }
}
