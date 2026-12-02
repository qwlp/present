# Live debugger demo

Compile with debug symbols, then run:

```sh
mkdir -p /tmp/library-demo
javac -g -d /tmp/library-demo code/*.java
java -cp /tmp/library-demo Demo
```

For an IDE, open `code/Demo.java`, set a method breakpoint on `Demo.checkpoint`, and start **Debug Demo.main**. At each stop, select the caller (`structures`, `searching`, etc.) in the call stack to see its local variables. Use Step Out to return to that caller, then Step Into on an operation you want to explain. Resume to reach the next checkpoint.

| Section | Inspect or step into |
| --- | --- |
| Structures loaded | `array.items`, `bst.root`, `hash.buckets`; add/find/display |
| Book #105 removed | Array shifts, BST successor for a root with two children, hash removal; sizes are 9 |
| Search result | `target`, `linear`, `binary`; first/middle/last/missing cases |
| Sort complete | `order`, `insertion`, `merge`, and both comparison counts |
| TimSort input/output | `runs`, `comparisons[0]`; four runs of 16 books become 1 through 64 |
| Stable year order | `arrivals`, `byYear`, `stableOrder`; expected `DGBEHACF` |
| Limits | `small`, `overflowRejected`, BST heights 4/10, hash chains 1/10 |

To show the algorithms changing their variables, also break on `Searching.binarySearch` (`low`, `high`, `mid`), `Sorting.insertionSort` (`i`, `j`, `key`), or `Sorting.merge` (`i`, `j`, `k`). `BookArray.remove`, `BookBST.remove`, and `BookHashMap.find` show the data structure operations directly.

For TimSort, attach your JDK source archive and step into the comparator overload of `Arrays.sort`. This calls the JDK implementation. In `jdb`, `stop in java.util.TimSort.sort` breaks inside it. The small stability example takes its binary insertion path; the 64-book example uses runs and merging. Do not claim we implemented TimSort ourselves.

`binarySearch` first checks sortedness by scanning the input. Step over this guard when explaining the binary loop; its scan is separate from the reported key comparison count.

Without an IDE:

```sh
jdb -classpath /tmp/library-demo -sourcepath code Demo
```

At the `jdb` prompt:

```text
stop in Demo.checkpoint
run
up
locals
```

`up` selects the caller. Use `dump array`, `dump bst`, or `dump hash` in the structures frame. `cont` reaches the next checkpoint; repeat `up` and `locals`. Use `step` to enter a method, `next` to step over it, and `step up` to finish it.

For a short presentation, show the loaded structures, step into one operation, compare the search/sort counts, then show TimSort stability and the limits. Run without the debugger once beforehand: it should finish with **All demo checks passed.**

The live demo uses small inputs so the debugger stays readable. `Main` and `WildcardBenchmark` remain the separate timing experiments.
