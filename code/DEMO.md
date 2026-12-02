# Live debugger demo

Compile with debug symbols:

```sh
mkdir -p /tmp/library-demo
javac -g -d /tmp/library-demo code/*.java
```

Run once before presenting:

```sh
java -cp /tmp/library-demo Demo
```

It should finish with **All demo checks passed.**

## Presenting in an IDE

Open `Demo.java` and start **Debug Demo.main**.

Set a breakpoint on the print line inside `checkpoint`.

At each stop, select the calling method in the call stack to inspect its variables. Step out of `checkpoint`, then step into the operation you want to explain.

| Method | What to show |
| --- | --- |
| `showStructures` | `bookArray`, `bookTree`, `bookMap`; add, find, display, remove |
| `showSearching` | `target`, `linearResult`, `binaryResult`; compare their counts |
| `compareSorts` | `inputOrder`, `insertionBooks`, `mergeBooks`; compare the results |
| `showArrayLimit` | `smallArray`, `thirdBookAdded`, `booksStored` |
| `showTreeLimit` | `mixedTree`, `sortedTree`, and their heights: 4 versus 10 |
| `showHashCollisions` | `spreadMap`, `collisionMap`, and chain lengths: 1 versus 10 |

Start by explaining `main`. Each call introduces one part of the demo.

Step over `createBooks`, `createBook`, and the checking helpers at the bottom of the file. Step into the actual structure/search/sort methods when showing how an algorithm works.

Useful extra breakpoints: `BookArray.remove`, `BookBST.remove`, `BookHashMap.find`, `Searching.binarySearch`, `Sorting.insertionSort`, and `Sorting.merge`.

Binary Search checks that its input is sorted before entering the binary loop. Its reported comparison count covers the binary loop.

## Using jdb

```sh
jdb -classpath /tmp/library-demo -sourcepath code Demo
```

At the prompt:

```text
stop in Demo.checkpoint
run
up
locals
```

`up` selects the caller. At the first stop, try `dump bookArray`, `dump bookTree`, or `dump bookMap`.

Use `cont` for the next checkpoint, `step` to enter a method, `next` to step over it, and `step up` to finish it.

The demo uses small inputs for readable debugging. `Main` remains the separate timing experiment.
