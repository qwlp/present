import java.util.Arrays;
import java.util.Comparator;
import java.util.Locale;
import java.util.Random;

/** Reproducible wildcard comparison; does not replace the coursework benchmark. */
public class WildcardBenchmark {
    private static volatile int sink;
    private static final Comparator<Book> BY_NUMBER = Comparator.comparingInt(Book::getBookNumber);

    private static Book[] input(String order, int n) {
        Book[] books = new Book[n];
        for (int i = 0; i < n; i++) books[i] = new Book(i, "Book " + i, 2000 + i % 20);
        Random rng = new Random(2711);
        if (order.equals("Random")) {
            for (int i = n - 1; i > 0; i--) {
                int j = rng.nextInt(i + 1);
                Book temp = books[i]; books[i] = books[j]; books[j] = temp;
            }
        } else if (order.equals("Reverse")) {
            for (int i = 0; i < n / 2; i++) {
                Book temp = books[i]; books[i] = books[n - 1 - i]; books[n - 1 - i] = temp;
            }
        } else if (order.equals("Sorted runs")) {
            // Ten ascending batches, delivered in reverse batch order.
            Book[] ordered = books.clone();
            int batch = n / 10;
            for (int i = 0; i < n; i++) books[i] = ordered[(9 - i / batch) * batch + i % batch];
        }
        return books;
    }

    private static void sort(Book[] books, int algorithm) {
        if (algorithm == 0) Sorting.insertionSort(books);
        else if (algorithm == 1) Sorting.mergeSort(books);
        else Arrays.sort(books, BY_NUMBER);
    }

    public static void main(String[] args) {
        Locale.setDefault(Locale.US);
        int n = 10000, runs = 7, warmups = 6;
        String[] orders = {"Random", "Sorted", "Reverse", "Sorted runs"};
        String[] algorithms = {"Insertion Sort", "Merge Sort", "TimSort (JDK)"};
        System.out.printf("{\"size\":%d,\"runs\":%d,\"warmups\":%d,\"statistic\":\"median\",\"java\":\"%s\",\"results\":[", n, runs, warmups, System.getProperty("java.version"));
        boolean first = true;
        for (String order : orders) {
            Book[] source = input(order, n);
            double[][] elapsed = new double[3][runs];
            for (int r = -warmups; r < runs; r++) {
                // Rotate the execution order to reduce consistent ordering bias.
                for (int offset = 0; offset < 3; offset++) {
                    int a = Math.floorMod(r + offset, 3);
                    Book[] data = source.clone();
                    long start = System.nanoTime();
                    sort(data, a);
                    double ms = (System.nanoTime() - start) / 1_000_000.0;
                    if (!Sorting.isSorted(data)) throw new AssertionError("Unsorted result");
                    sink = data[n - 1].getBookNumber();
                    if (r >= 0) elapsed[a][r] = ms;
                }
            }
            for (int a = 0; a < 3; a++) {
                Book[] counted = source.clone();
                long comparisons;
                if (a == 0) comparisons = Sorting.insertionSort(counted);
                else if (a == 1) comparisons = Sorting.mergeSort(counted);
                else {
                    long[] count = {0};
                    Arrays.sort(counted, (left, right) -> { count[0]++; return BY_NUMBER.compare(left, right); });
                    comparisons = count[0];
                }
                double[] sortedTimes = elapsed[a].clone(); Arrays.sort(sortedTimes);
                if (!first) System.out.print(","); first = false;
                System.out.printf("{\"order\":\"%s\",\"algorithm\":\"%s\",\"medianMs\":%.6f,\"comparisons\":%d,\"verified\":true,\"runsMs\":[", order, algorithms[a], sortedTimes[runs / 2], comparisons);
                for (int r = 0; r < runs; r++) System.out.printf("%s%.6f", r == 0 ? "" : ",", elapsed[a][r]);
                System.out.print("]}");
            }
        }
        System.out.println("]}");
    }
}
