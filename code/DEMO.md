# Short debugger demo

`Demo.java` is one `main` method with five books.

```sh
mkdir -p /tmp/library-demo
javac -g -d /tmp/library-demo code/*.java
java -cp /tmp/library-demo Demo
```

Debug `Demo.main`. Put breakpoints on `array.find(104)`, `Sorting.insertionSort`, and `Searching.linearSearch`. Step into each operation; all demo variables stay in `main`.

1. Add books. Expand `array`, `tree`, and `map`.
2. Find #104, then remove #105. Watch the array shift and the tree root change.
3. Sort identical copies. Compare `insertionCount` and `mergeCount`.
4. Search sorted books for #108. Compare `linear.comparisons` and `binary.comparisons`.

The map has three buckets, so you can inspect collisions too. Use the existing `Main` program for the longer tests and benchmarks.

For `jdb`:

```sh
jdb -classpath /tmp/library-demo -sourcepath code Demo
```

```text
stop in BookArray.find
run
up
locals
```

Use `step` to enter a method, `next` to step over it, and `cont` to continue.
