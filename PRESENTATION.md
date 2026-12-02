# Riverside Library presentation

Live deck: https://qwlp.github.io/present/

All sixteen slides are Manim-rendered 3840 × 2160 videos at 30 fps. The original black canvas, Latin Modern font, layout helpers, colors, and minimal video player are shared throughout. The four TimSort wildcard scenes follow the sorting race. They demonstrate binary insertion, natural runs and merging, stable sorting, and measured comparisons across four input orders. A live debugger demo section follows the wildcard (slide 13); run `Demo` using the instructions in [code/DEMO.md](code/DEMO.md). The final slide thanks Tim Peters and includes his photograph from the PyCon US Blog.

Click to advance; click the left edge to go back. Left/Right changes slides, R replays, and F enters fullscreen. Swipe navigation and Home/End are supported. Direct links `#slide-9` through `#slide-12` open the wildcard section. Each animation plays automatically and holds its final frame.

To recompile all slides, install Manim, then run from the repository root:

```sh
python -m manim --media_dir media presentation.py -a
python render_presentation.py
```

The packaging script copies the rendered videos into `slides/` in presentation order and rebuilds `Group_1_3b1b_Presentation.mp4`. It can also print a render command and assemble review contact sheets. Run `python render_presentation.py --help` for options.

Preview from the repository root:

```sh
python -m http.server 8765
```

Open http://localhost:8765/ in a browser. The website needs no JavaScript dependencies or build step after the videos have been rendered. GitHub Pages serves the root of `main`.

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

## Closing photograph

The final Manim scene uses the original photo of Tim Peters from the official PyCon US Blog, in a post by Jeremy Hylton dated March 27, 2005. The photograph is displayed without cropping or recoloring. The source is credited on the slide.

Post: https://pycon.blogspot.com/2005/03/tim-peters.html

Original image: https://photos1.blogger.com/img/236/4334/1024/DSCN0387.jpg
