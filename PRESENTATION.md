# Riverside Library presentation

Live deck: https://qwlp.github.io/present/

The original ten video slides are retained. Four interactive TimSort slides follow the sorting race, making fourteen slides in total. The new section covers the hybrid algorithm, natural runs, stability, and measured comparisons. Use Previous/Next, Left/Right, R to replay, and F for fullscreen. Each demo has its own controls. Direct slide links use `#slide-9` through `#slide-12` for the wildcard section.

Preview from the repository root:

```sh
python -m http.server 8765
```

Open http://localhost:8765/ in a browser. No build step, external JavaScript dependencies, or hosting change is required. GitHub Pages serves the root of `main`.

## Wildcard measurements

`wildcard_results.json` contains a separate, reproducible experiment. It does not replace `benchmark_results.json` or the original coursework results. Run it with:

```sh
mkdir -p /tmp/present-java
javac -d /tmp/present-java code/Book.java code/Sorting.java code/WildcardBenchmark.java
java -cp /tmp/present-java WildcardBenchmark > wildcard_results.json
```

Each case uses 10,000 books, six warm-up sorts per algorithm, seven measured sorts, and the median elapsed time. Input cloning is outside the timed region. Algorithm execution order rotates between runs. Comparisons are counted separately from timing. Sorted runs are ten ascending batches arranged in reverse batch order. All results are checked for sorted order. This is a small educational benchmark, not JMH; timings depend on JVM, hardware, and warm-up.

Insertion Sort and Merge Sort use the group's implementations. The wildcard uses Java's `Arrays.sort(Book[], Comparator)`, backed by OpenJDK TimSort. It is clearly identified as a library implementation. The run animation is an explanatory trace of 64 unique keys; its minimum run length is 16. The full implementation also extends short runs by binary insertion sort and uses a run stack and galloping. Equal-key stability is demonstrated separately using publication year.

Algorithm reference: https://github.com/openjdk/jdk/blob/master/src/java.base/share/classes/java/util/TimSort.java
