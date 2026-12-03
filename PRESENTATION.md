# Riverside Library presentation

Live deck: https://qwlp.github.io/present/

The thirteen slides use the original Manim style: black canvas, Latin Modern font, and blue highlights. All videos are 3840 × 2160 at 60 fps.

Slides 6–8 explain limitations through animated insertion, lookup counters, collisions, overflow, and array shifting. The live-demo cue is [slide 11](https://qwlp.github.io/present/#slide-11), which outlines the four debugger steps before you alt-tab to `Demo.java`. See [the debugger guide](code/DEMO.md) for launch instructions and breakpoints.

Controls:
- Click (or `→` / `Space` / `PageDown`) to advance; click the left edge (or `←` / `PageUp`) to go back
- `P` or `K` to pause/resume mid-animation
- `R` to replay the current slide
- `G` (or click the slide counter) to open the slide jump menu; `Esc` to close
- `F` for fullscreen, `Home` / `End` for first/last slide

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
