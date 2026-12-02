# Riverside Library presentation

Live deck: https://qwlp.github.io/present/

The eleven slides use the original Manim style: black canvas, Latin Modern font, and blue highlights. All videos are 3840 × 2160 at 30 fps.

The live-demo cue is [slide 9](https://qwlp.github.io/present/#slide-9). It has only a title and animated book records. Switch to `Demo.java` to show the three data structures, Linear and Binary Search, Insertion and Merge Sort, and their limitations. See [the debugger guide](code/DEMO.md) for launch instructions and breakpoints.

Click to advance; click the left edge to go back. Left/Right changes slides, R replays, F enters fullscreen, and Home/End jumps to the first/last slide. Each video holds its final frame.

Render all slides and package the videos:

```sh
python -m manim --media_dir media presentation.py -a
python render_presentation.py
```

Preview the website:

```sh
python -m http.server 8765
```

Open http://localhost:8765/. GitHub Pages serves the root of `main`.
