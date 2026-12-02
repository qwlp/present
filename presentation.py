import os
import manimpango
from manim import *

# -----------------------------------------------------------------------------
# Register authentic Computer Modern (Latin Modern Roman) for Manim Text
# -----------------------------------------------------------------------------
_FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
for _fn in ("lmroman10-regular.otf", "lmroman10-bold.otf", "lmroman10-italic.otf"):
    _path = os.path.join(_FONT_DIR, _fn)
    if os.path.exists(_path):
        manimpango.register_font(_path)

FONT = "Latin Modern Roman"

# -----------------------------------------------------------------------------
# Classic 3Blue1Brown Aesthetic in 4K UHD (3840x2160)
# Pure black canvas, Computer Modern font, ZERO colored borders
# -----------------------------------------------------------------------------
config.background_color = "#000000"
config.frame_rate = 30
config.pixel_width = 3840
config.pixel_height = 2160

BG_TILE = "#181C22"
BG_TILE_HI = "#262C36"
FG = "#ECECEC"
DIM = "#8B949E"
ACCENT = BLUE_C       # #58C4DD (classic 3b1b blue)
ALERT = RED_C         # #FC6255 (sparingly for slow / broken cases)
LINE_COL = "#3A404A"


def T(s, size=26, color=FG, weight=NORMAL, slant=NORMAL):
    """Computer Modern (Latin Modern Roman) Text helper."""
    return Text(s, font=FONT, font_size=size, color=color, weight=weight, slant=slant)


def tile(w, h, fill=BG_TILE, opacity=1.0):
    """Borderless flat rectangle (zero stroke)."""
    return Rectangle(width=w, height=h, fill_color=fill, fill_opacity=opacity, stroke_width=0)


def header(title):
    return T(title, size=36, color=FG, weight=BOLD).to_edge(UP, buff=0.48).to_edge(LEFT, buff=0.75)


# -----------------------------------------------------------------------------
# SLIDE 1: COVER
# -----------------------------------------------------------------------------
class Slide01Cover(Scene):
    def construct(self):
        title = T("Riverside Library", size=64, color=FG, weight=BOLD).shift(UP * 0.65)
        rule = Line(LEFT * 2.8, RIGHT * 2.8, color=ACCENT, stroke_width=2.2).next_to(title, DOWN, buff=0.35)
        sub = T("The Right Tool for the Job", size=32, color=ACCENT).next_to(rule, DOWN, buff=0.35)
        meta1 = T("Group 1, CTEC2711 Data Structures and Algorithms", size=19, color=DIM)
        meta2 = T("De Montfort University Cambodia", size=18, color=DIM)
        members = T("Sokpiseth Thin, Panya Phal, Phirom Sean", size=18, color=DIM)
        meta = VGroup(meta1, meta2, members).arrange(DOWN, buff=0.10).to_edge(DOWN, buff=0.60)

        self.play(Write(title), run_time=0.9)
        self.play(Create(rule), FadeIn(sub, shift=UP * 0.15), FadeIn(meta), run_time=0.7)
        self.wait(1.5)


# -----------------------------------------------------------------------------
# SLIDE 2: WHAT WE ARE DOING
# -----------------------------------------------------------------------------
class Slide02Problem(Scene):
    def construct(self):
        h = header("What We Are Doing")
        self.play(FadeIn(h), run_time=0.4)

        desc1 = T(
            "Riverside Library stores each book with a book number, title, and year.",
            size=24, color=FG,
        )
        desc2 = T(
            "We built the core data structures and algorithms in Java,",
            size=22, color=DIM,
        )
        desc3 = T(
            "tested them on 100 to 10,000 books, and found the fastest option.",
            size=22, color=DIM,
        )
        intro = VGroup(desc1, desc2, desc3).arrange(DOWN, buff=0.14).move_to([0, 1.55, 0])
        self.play(FadeIn(intro, shift=UP * 0.12), run_time=0.65)

        pillars = [
            ("3 Data Structures", "Array, BST, and Hash Map"),
            ("2 Search Algorithms", "Linear and Binary Search"),
            ("2 Sorts + Wildcard", "Insertion, Merge, and TimSort"),
        ]
        cols = VGroup()
        for title_s, sub_s in pillars:
            bg = tile(3.95, 1.55, fill=BG_TILE)
            t1 = T(title_s, size=24, color=ACCENT, weight=BOLD).move_to(bg.get_center() + UP * 0.25)
            t2 = T(sub_s, size=18, color=FG).move_to(bg.get_center() + DOWN * 0.28)
            cols.add(VGroup(bg, t1, t2))

        cols.arrange(RIGHT, buff=0.34).move_to([0, -0.55, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.18) for c in cols], lag_ratio=0.14), run_time=0.85)

        focus = VGroup(
            T("Most common desk task:", size=21, color=DIM),
            T("looking up a book by its book number", size=22, color=ACCENT, weight=BOLD),
        ).arrange(RIGHT, buff=0.18).to_edge(DOWN, buff=0.65)
        self.play(FadeIn(focus, shift=UP * 0.12), run_time=0.45)
        self.wait(1.6)


# -----------------------------------------------------------------------------
# SLIDE 3: THREE STRUCTURES BUILT FROM SCRATCH
# -----------------------------------------------------------------------------
class Slide03Structures(Scene):
    def construct(self):
        h = header("Three Structures We Built")
        self.play(FadeIn(h), run_time=0.4)

        xs = [-4.3, 0.0, 4.3]

        # 1. Array
        t1 = T("Array", size=28, color=FG, weight=BOLD).move_to([xs[0], 1.9, 0])
        arr_boxes = VGroup(*[
            VGroup(tile(0.62, 0.52, BG_TILE), T(str(v), size=17, color=FG))
            for v in [101, 108, 103, 104]
        ]).arrange(RIGHT, buff=0.08).move_to([xs[0], 0.55, 0])
        b1 = VGroup(
            T("Add: O(1) at the end", size=19, color=DIM),
            T("Find: O(n) linear scan", size=19, color=ALERT),
            T("Remove: O(n) shifts left", size=19, color=ALERT),
        ).arrange(DOWN, buff=0.16).move_to([xs[0], -1.15, 0])

        # 2. BST
        t2 = T("Binary Search Tree", size=28, color=FG, weight=BOLD).move_to([xs[1], 1.9, 0])
        p_root = [xs[1], 1.05, 0]
        p_l = [xs[1] - 0.95, 0.15, 0]
        p_r = [xs[1] + 0.95, 0.15, 0]
        e1 = Line(p_root, p_l, color=LINE_COL, stroke_width=2.2).set_z_index(0)
        e2 = Line(p_root, p_r, color=LINE_COL, stroke_width=2.2).set_z_index(0)
        n_root = VGroup(tile(0.66, 0.44, BG_TILE), T("105", size=17)).move_to(p_root).set_z_index(2)
        n_l = VGroup(tile(0.66, 0.44, BG_TILE), T("102", size=17)).move_to(p_l).set_z_index(2)
        n_r = VGroup(tile(0.66, 0.44, BG_TILE), T("108", size=17)).move_to(p_r).set_z_index(2)
        bst_fig = VGroup(e1, e2, n_root, n_l, n_r)
        b2 = VGroup(
            T("Add: O(log n) average", size=19, color=DIM),
            T("Find: O(log n) average", size=19, color=FG),
            T("Remove: O(log n) average", size=19, color=FG),
        ).arrange(DOWN, buff=0.16).move_to([xs[1], -1.15, 0])

        # 3. Hash Map
        t3 = T("Hash Map", size=28, color=ACCENT, weight=BOLD).move_to([xs[2], 1.9, 0])
        hk = VGroup(tile(1.15, 0.46, BG_TILE_HI), T("h(104)", size=17, color=ACCENT)).move_to([xs[2] - 0.95, 0.55, 0])
        hb = VGroup(tile(0.75, 0.46, "#142D35", opacity=1.0), T("104", size=17, color=ACCENT, weight=BOLD)).move_to([xs[2] + 0.95, 0.55, 0])
        ha = Arrow(hk.get_right(), hb.get_left(), buff=0.1, color=ACCENT, stroke_width=2.2, max_tip_length_to_length_ratio=0.28)
        map_fig = VGroup(hk, ha, hb)
        b3 = VGroup(
            T("Add: O(1) direct bucket", size=19, color=ACCENT),
            T("Find: O(1) direct lookup", size=19, color=ACCENT),
            T("Remove: O(1) direct delete", size=19, color=ACCENT),
        ).arrange(DOWN, buff=0.16).move_to([xs[2], -1.15, 0])

        self.play(
            LaggedStart(
                FadeIn(t1, arr_boxes, b1, shift=UP * 0.15),
                FadeIn(t2, bst_fig, b2, shift=UP * 0.15),
                FadeIn(t3, map_fig, b3, shift=UP * 0.15),
                lag_ratio=0.18,
            ),
            run_time=1.0,
        )

        foot = T("All three passed our 10-book test (add, find, remove, display). Live demo: java Main", size=18, color=DIM).to_edge(DOWN, buff=0.55)
        self.play(FadeIn(foot), run_time=0.4)
        self.wait(1.5)


# -----------------------------------------------------------------------------
# SLIDE 4: LOOKUP RACE ANIMATION (Find #104)
# -----------------------------------------------------------------------------
class Slide04LookupRace(Scene):
    def construct(self):
        h = header("How Each Structure Finds Book #104")
        self.play(FadeIn(h), run_time=0.4)

        lbl_arr = VGroup(T("Array", size=24, weight=BOLD), T("O(n)", size=17, color=DIM)).arrange(DOWN, aligned_edge=LEFT, buff=0.05).move_to([-5.85, 1.85, 0], aligned_edge=LEFT)
        lbl_bst = VGroup(T("BST", size=24, weight=BOLD), T("O(log n)", size=17, color=DIM)).arrange(DOWN, aligned_edge=LEFT, buff=0.05).move_to([-5.85, -0.15, 0], aligned_edge=LEFT)
        lbl_map = VGroup(T("Hash Map", size=24, color=ACCENT, weight=BOLD), T("O(1)", size=17, color=DIM)).arrange(DOWN, aligned_edge=LEFT, buff=0.05).move_to([-5.85, -2.55, 0], aligned_edge=LEFT)

        arr_vals = [101, 108, 103, 109, 102, 107, 105, 104]
        arr_cells = VGroup()
        for i, v in enumerate(arr_vals):
            arr_cells.add(VGroup(tile(0.75, 0.60, BG_TILE), T(str(v), size=19, color=FG)).move_to([-2.95 + i * 0.83, 1.85, 0]))

        bst_pos = {
            105: [0.05, 0.50, 0],
            102: [-1.45, -0.25, 0],
            108: [1.55, -0.25, 0],
            101: [-2.25, -1.00, 0],
            104: [-0.65, -1.00, 0],
            107: [0.75, -1.00, 0],
            109: [2.35, -1.00, 0],
        }
        bst_edges = {}
        bst_edge_group = VGroup()
        for u, v in [(105, 102), (105, 108), (102, 101), (102, 104), (108, 107), (108, 109)]:
            line = Line(bst_pos[u], bst_pos[v], color=LINE_COL, stroke_width=2.0).set_z_index(0)
            bst_edges[(u, v)] = line
            bst_edge_group.add(line)

        bst_nodes = {}
        bst_node_group = VGroup()
        for k, pos in bst_pos.items():
            g = VGroup(tile(0.74, 0.44, BG_TILE), T(str(k), size=18, color=FG)).move_to(pos).set_z_index(2)
            bst_nodes[k] = g
            bst_node_group.add(g)

        hash_fn = VGroup(tile(2.15, 0.58, BG_TILE_HI), T("hash(104) = 4", size=19, color=ACCENT)).move_to([-2.30, -2.55, 0])
        buckets = VGroup()
        b_vals = {0: "100", 1: "101", 2: "", 3: "103", 4: "104", 5: "105"}
        for b in range(6):
            box = tile(0.68, 0.58, BG_TILE)
            idx = T(f"{b}", size=14, color=DIM).next_to(box, UP, buff=0.08)
            val = T(b_vals[b], size=18, color=FG)
            buckets.add(VGroup(box, val, idx).move_to([-0.40 + b * 0.76, -2.55, 0]))

        self.play(
            FadeIn(lbl_arr, lbl_bst, lbl_map),
            FadeIn(arr_cells, bst_edge_group, bst_node_group, hash_fn, buckets),
            run_time=0.65,
        )
        self.wait(0.4)

        jump_arrow = CurvedArrow(
            hash_fn.get_bottom() + DOWN * 0.08,
            buckets[4][0].get_bottom() + DOWN * 0.08,
            angle=0.32, color=ACCENT, stroke_width=2.5, tip_length=0.16,
        )

        res_map = VGroup(T("0.03 ms", size=24, color=ACCENT, weight=BOLD), T("43× faster than Array", size=15, color=ACCENT)).arrange(DOWN, aligned_edge=RIGHT, buff=0.05).move_to([6.25, -2.55, 0], aligned_edge=RIGHT)
        res_bst = VGroup(T("0.12 ms", size=24, color=FG, weight=BOLD), T("10× faster than Array", size=15, color=DIM)).arrange(DOWN, aligned_edge=RIGHT, buff=0.05).move_to([6.25, -0.15, 0], aligned_edge=RIGHT)
        res_arr = VGroup(T("1.20 ms", size=24, color=ALERT, weight=BOLD), T("checks one by one", size=15, color=DIM)).arrange(DOWN, aligned_edge=RIGHT, buff=0.05).move_to([6.25, 1.85, 0], aligned_edge=RIGHT)

        self.play(
            Create(jump_arrow),
            buckets[4][0].animate.set_fill(ACCENT, opacity=1.0),
            buckets[4][1].animate.set_color(BLACK),
            bst_nodes[105][0].animate.set_fill(BG_TILE_HI),
            arr_cells[0][0].animate.set_fill(BG_TILE_HI),
            run_time=0.5,
        )
        self.play(FadeIn(res_map, shift=LEFT * 0.15), run_time=0.25)

        self.play(
            bst_edges[(105, 102)].animate.set_color(FG).set_stroke(width=3.0),
            bst_nodes[102][0].animate.set_fill(BG_TILE_HI),
            arr_cells[1][0].animate.set_fill(BG_TILE_HI),
            run_time=0.4,
        )

        self.play(
            bst_edges[(102, 104)].animate.set_color(FG).set_stroke(width=3.0),
            bst_nodes[104][0].animate.set_fill(FG, opacity=1.0),
            bst_nodes[104][1].animate.set_color(BLACK),
            arr_cells[2][0].animate.set_fill(BG_TILE_HI),
            run_time=0.4,
        )
        self.play(FadeIn(res_bst, shift=LEFT * 0.15), run_time=0.25)

        for i in range(3, 8):
            if i == 7:
                self.play(
                    arr_cells[i][0].animate.set_fill(ALERT, opacity=1.0),
                    arr_cells[i][1].animate.set_color(BLACK),
                    run_time=0.28,
                )
            else:
                self.play(arr_cells[i][0].animate.set_fill(BG_TILE_HI), run_time=0.24)

        self.play(FadeIn(res_arr, shift=LEFT * 0.15), run_time=0.3)
        self.wait(1.6)


# -----------------------------------------------------------------------------
# SLIDE 5: MEASURED TIMING CURVES
# -----------------------------------------------------------------------------
class Slide05Benchmarks(Scene):
    def construct(self):
        h = header("Measured Speed from 100 to 10,000 Books")
        self.play(FadeIn(h), run_time=0.4)

        leg = VGroup(
            VGroup(Line(ORIGIN, RIGHT * 0.45, color=ALERT, stroke_width=3.5), T("Array", size=19, color=FG)).arrange(RIGHT, buff=0.14),
            VGroup(Line(ORIGIN, RIGHT * 0.45, color=DIM, stroke_width=3.5), T("BST", size=19, color=FG)).arrange(RIGHT, buff=0.14),
            VGroup(Line(ORIGIN, RIGHT * 0.45, color=ACCENT, stroke_width=3.5), T("Hash Map", size=19, color=ACCENT, weight=BOLD)).arrange(RIGHT, buff=0.14),
        ).arrange(RIGHT, buff=0.75).move_to([0, 2.35, 0])
        self.play(FadeIn(leg), run_time=0.35)

        def build_chart(cx, title_str, y_max, y_step, data_arr, data_bst, data_map, labels_end):
            ax = Axes(
                x_range=[0.8, 3.2, 1],
                y_range=[0, y_max, y_step],
                x_length=4.9,
                y_length=3.45,
                axis_config={"color": LINE_COL, "stroke_width": 1.8, "include_tip": False, "tick_size": 0.06},
            ).move_to([cx, -0.35, 0])

            ctitle = T(title_str, size=22, color=FG, weight=BOLD).next_to(ax, UP, buff=0.28)
            xlabels = VGroup(
                T("100", size=16, color=DIM).next_to(ax.c2p(1, 0), DOWN, buff=0.16),
                T("1,000", size=16, color=DIM).next_to(ax.c2p(2, 0), DOWN, buff=0.16),
                T("10,000", size=16, color=DIM).next_to(ax.c2p(3, 0), DOWN, buff=0.16),
            )
            ylabels = VGroup()
            yv = 0.0
            while yv <= y_max + 1e-6:
                ylabels.add(T(f"{yv:.1f}", size=15, color=DIM).next_to(ax.c2p(0.8, yv), LEFT, buff=0.14))
                yv += y_step

            def mk_series(vals, col):
                pts = [ax.c2p(i + 1, v) for i, v in enumerate(vals)]
                path = VMobject(color=col, stroke_width=3.2).set_points_as_corners(pts)
                dots = VGroup(*[Dot(p, radius=0.065, color=col) for p in pts])
                return path, dots, pts[-1]

            p_a, d_a, e_a = mk_series(data_arr, ALERT)
            p_b, d_b, e_b = mk_series(data_bst, DIM)
            p_m, d_m, e_m = mk_series(data_map, ACCENT)

            l_a = T(labels_end[0], size=17, color=ALERT, weight=BOLD).next_to(e_a, RIGHT, buff=0.14)
            l_b = T(labels_end[1], size=17, color=DIM).next_to(e_b, UP, buff=0.14)
            l_m = T(labels_end[2], size=17, color=ACCENT, weight=BOLD).next_to(e_m, RIGHT, buff=0.14)

            return ax, ctitle, xlabels, ylabels, (p_a, d_a, l_a), (p_b, d_b, l_b), (p_m, d_m, l_m)

        c1 = build_chart(-3.35, "Time for 1,000 Lookups (ms)", 1.4, 0.4, [0.1912, 0.6446, 1.2026], [0.0541, 0.0826, 0.1152], [0.0376, 0.0415, 0.0278], ("1.20", "0.12", "0.03"))
        c2 = build_chart(3.25, "Time for 100 Removals (ms)", 1.8, 0.6, [0.0567, 0.2514, 1.6175], [0.0216, 0.0111, 0.0156], [0.0061, 0.0024, 0.0069], ("1.62", "0.016", "0.007"))

        self.play(FadeIn(c1[0], c1[1], c1[2], c1[3], c2[0], c2[1], c2[2], c2[3]), run_time=0.55)
        self.play(
            Create(c1[4][0]), Create(c2[4][0]), FadeIn(c1[4][1], c2[4][1], c1[4][2], c2[4][2]),
            Create(c1[5][0]), Create(c2[5][0]), FadeIn(c1[5][1], c2[5][1], c1[5][2], c2[5][2]),
            Create(c1[6][0]), Create(c2[6][0]), FadeIn(c1[6][1], c2[6][1], c1[6][2], c2[6][2]),
            run_time=1.3,
        )

        foot = T("With 10,000 books, Hash Map finds books 43× faster and removes them 234× faster than Array.", size=19, color=ACCENT).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(foot), run_time=0.4)
        self.wait(1.6)


# -----------------------------------------------------------------------------
# SLIDE 6: DELIBERATE BREAK TESTS
# -----------------------------------------------------------------------------
class Slide06BreakTests(Scene):
    def construct(self):
        h = header("How Each Structure Breaks")
        div = Line(UP * 2.4, DOWN * 2.75, color=LINE_COL, stroke_width=1.2)
        self.play(FadeIn(h, div), run_time=0.45)

        t_l = VGroup(
            T("BST: Sorted Input", size=24, color=FG, weight=BOLD),
            T("Tree collapses into a single chain", size=17, color=DIM),
        ).arrange(DOWN, buff=0.08).move_to([-3.3, 2.25, 0])

        t_r = VGroup(
            T("Hash Map: Colliding Keys", size=24, color=FG, weight=BOLD),
            T("All keys pile into bucket 0", size=17, color=DIM),
        ).arrange(DOWN, buff=0.08).move_to([3.3, 2.25, 0])

        self.play(FadeIn(t_l, t_r), run_time=0.35)

        keys = [101, 102, 103, 104, 105]
        nodes, edges = [], []
        sx, sy, dx, dy = -5.1, 1.30, 0.88, -0.62
        for i, k in enumerate(keys):
            pos = [sx + i * dx, sy + i * dy, 0]
            node = VGroup(tile(0.72, 0.44, BG_TILE), T(str(k), size=18, color=FG)).move_to(pos).set_z_index(2)
            if i > 0:
                prev = [sx + (i - 1) * dx, sy + (i - 1) * dy, 0]
                edge = Line(prev, pos, color=LINE_COL, stroke_width=2.2).set_z_index(0)
                edges.append(edge)
                self.play(Create(edge), FadeIn(node, scale=0.9), run_time=0.3)
            else:
                self.play(FadeIn(node, scale=0.9), run_time=0.3)
            nodes.append(node)

        self.play(
            *[n[0].animate.set_fill("#3B1615", opacity=1.0) for n in nodes],
            *[n[1].animate.set_color(ALERT) for n in nodes],
            *[e.animate.set_color(ALERT) for e in edges],
            run_time=0.45,
        )
        kl = VGroup(
            T("Tree height jumped from 30 to 10,000", size=18, color=DIM),
            T("179× slower lookups", size=28, color=ALERT, weight=BOLD),
        ).arrange(DOWN, buff=0.10).move_to([-3.3, -2.45, 0])
        self.play(FadeIn(kl, shift=UP * 0.12), run_time=0.4)

        buckets = VGroup()
        for b in range(4):
            bg = tile(0.76, 0.50, "#3B1615" if b == 0 else BG_TILE, opacity=1.0)
            lb = T(f"[{b}]", size=18, color=ALERT if b == 0 else DIM, weight=BOLD if b == 0 else NORMAL)
            buckets.add(VGroup(bg, lb).move_to([1.15, 1.30 - b * 0.64, 0]))
        self.play(FadeIn(buckets), run_time=0.35)

        prev_r = buckets[0][0].get_right()
        for i, ck in enumerate(["20k", "40k", "60k", "80k"]):
            node = VGroup(tile(0.74, 0.46, "#3B1615", opacity=1.0), T(ck, size=17, color=ALERT, weight=BOLD)).move_to([2.52 + i * 1.16, 1.30, 0])
            arr = Arrow(prev_r, node[0].get_left(), buff=0.06, color=ALERT, stroke_width=2.0, max_tip_length_to_length_ratio=0.34)
            prev_r = node[0].get_right()
            self.play(GrowArrow(arr), FadeIn(node, shift=RIGHT * 0.12), run_time=0.32)

        kr = VGroup(
            T("Longest chain grew from 1 to 10,000", size=18, color=DIM),
            T("287× slower lookups", size=28, color=ALERT, weight=BOLD),
        ).arrange(DOWN, buff=0.10).move_to([3.3, -2.45, 0])
        self.play(FadeIn(kr, shift=UP * 0.12), run_time=0.4)

        foot = T("Fixed-size Array (capacity 100): simply rejects the 101st book.", size=18, color=DIM).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(foot), run_time=0.35)
        self.wait(1.6)


# -----------------------------------------------------------------------------
# SLIDE 7: SEARCHING RACE
# -----------------------------------------------------------------------------
class Slide07SearchRace(Scene):
    def construct(self):
        h = header("Linear Search vs Binary Search")
        self.play(FadeIn(h), run_time=0.4)

        n = 16
        cw, gap = 0.66, 0.06
        sx = -((n - 1) * (cw + gap)) / 2

        def build_row(y):
            row = VGroup()
            for i in range(n):
                g = VGroup(tile(cw, 0.60, BG_TILE), T(str(i + 1), size=18, color=FG))
                g.move_to([sx + i * (cw + gap), y, 0])
                row.add(g)
            return row

        l_lin = T("Linear Search (checks one by one)", size=22, color=FG, weight=BOLD).move_to([sx - 0.33, 2.15, 0], aligned_edge=LEFT)
        c_lin = T("Checks: 0", size=21, color=ALERT, weight=BOLD).move_to([-sx + 0.33, 2.15, 0], aligned_edge=RIGHT)
        r_lin = build_row(1.35)

        l_bin = T("Binary Search (cuts search space in half)", size=22, color=ACCENT, weight=BOLD).move_to([sx - 0.33, -0.15, 0], aligned_edge=LEFT)
        c_bin = T("Checks: 0", size=21, color=ACCENT, weight=BOLD).move_to([-sx + 0.33, -0.15, 0], aligned_edge=RIGHT)
        r_bin = build_row(-0.95)

        self.play(FadeIn(l_lin, c_lin, r_lin, l_bin, c_bin, r_bin), run_time=0.6)
        self.wait(0.35)

        bin_steps = [(7, range(0, 8)), (11, range(8, 12)), (13, range(12, 14)), (14, [])]
        for step in range(15):
            anims = []
            if step == 14:
                anims += [r_lin[step][0].animate.set_fill(ALERT, opacity=1.0), r_lin[step][1].animate.set_color(BLACK)]
            else:
                anims.append(r_lin[step][0].animate.set_fill(BG_TILE_HI))
            anims.append(Transform(c_lin, T(f"Checks: {step + 1}", size=21, color=ALERT, weight=BOLD).move_to(c_lin, aligned_edge=RIGHT)))

            if step < len(bin_steps):
                mid, disc = bin_steps[step]
                if mid == 14:
                    anims += [r_bin[mid][0].animate.set_fill(ACCENT, opacity=1.0), r_bin[mid][1].animate.set_color(BLACK)]
                else:
                    anims.append(r_bin[mid][0].animate.set_fill(ACCENT, opacity=0.3))
                    for d in disc:
                        anims.append(r_bin[d].animate.set_opacity(0.15))
                anims.append(Transform(c_bin, T(f"Checks: {step + 1}", size=21, color=ACCENT, weight=BOLD).move_to(c_bin, aligned_edge=RIGHT)))

            self.play(*anims, run_time=0.42 if step < 4 else 0.14)

        res = VGroup(
            T("With 10,000 books: Linear checks up to", size=21, color=DIM),
            T("10,000", size=23, color=ALERT, weight=BOLD),
            T("while Binary checks at most", size=21, color=DIM),
            T("14", size=23, color=ACCENT, weight=BOLD),
            T("(714× fewer)", size=21, color=FG),
        ).arrange(RIGHT, buff=0.16).move_to([0, -2.50, 0])
        note = T("Binary Search only works if the book list is already sorted first.", size=18, color=DIM).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(res, note, shift=UP * 0.12), run_time=0.5)
        self.wait(1.6)


# -----------------------------------------------------------------------------
# SLIDE 8: SORTING RACE
# -----------------------------------------------------------------------------
class Slide08SortingRace(Scene):
    def construct(self):
        h = header("Sorting Race: Reverse-Ordered Books")
        div = Line(UP * 2.45, DOWN * 2.1, color=LINE_COL, stroke_width=1.2)
        self.play(FadeIn(h, div), run_time=0.45)

        t_ins = T("Insertion Sort  O(n²)", size=25, color=FG, weight=BOLD).move_to([-3.3, 2.25, 0])
        t_mrg = T("Merge Sort  O(n log n)", size=25, color=ACCENT, weight=BOLD).move_to([3.3, 2.25, 0])
        c_ins = T("Comparisons: 0", size=19, color=DIM).move_to([-3.3, 1.75, 0])
        c_mrg = T("Comparisons: 0", size=19, color=DIM).move_to([3.3, 1.75, 0])

        init_vals = [8, 7, 6, 5, 4, 3, 2, 1]
        bw, bgap, by = 0.46, 0.14, -1.65

        def make_bars(cx, col, op=1.0):
            bars = []
            xs = [cx + (i - 3.5) * (bw + bgap) for i in range(8)]
            for i, v in enumerate(init_vals):
                bh = 0.32 * v
                r = tile(bw, bh, col, opacity=op).move_to([xs[i], by + bh / 2, 0])
                num = T(str(v), size=16, color=DIM).next_to(r, DOWN, buff=0.10)
                bars.append(VGroup(r, num))
            return bars, xs

        ins_bars, ins_xs = make_bars(-3.3, ALERT, op=0.85)
        mrg_bars, mrg_xs = make_bars(3.3, ACCENT, op=0.95)
        self.play(FadeIn(t_ins, t_mrg, c_ins, c_mrg, *ins_bars, *mrg_bars), run_time=0.6)
        self.wait(0.35)

        arr = list(init_vals)
        swaps = []
        for i in range(1, len(arr)):
            j = i
            while j > 0 and arr[j - 1] > arr[j]:
                swaps.append((j - 1, j))
                arr[j - 1], arr[j] = arr[j], arr[j - 1]
                j -= 1

        mrg_states = [
            ([7, 8, 5, 6, 3, 4, 1, 2], 4),
            ([5, 6, 7, 8, 1, 2, 3, 4], 8),
            ([1, 2, 3, 4, 5, 6, 7, 8], 12),
        ]
        mrg_map = {v: b for v, b in zip(init_vals, mrg_bars)}

        for idx, (a, b) in enumerate(swaps):
            anims = [
                ins_bars[a].animate.set_x(ins_xs[b]),
                ins_bars[b].animate.set_x(ins_xs[a]),
                Transform(c_ins, T(f"Comparisons: {idx + 1}", size=19, color=ALERT).move_to(c_ins)),
            ]
            ins_bars[a], ins_bars[b] = ins_bars[b], ins_bars[a]

            if idx in (2, 5, 8):
                order, mc = mrg_states[{2: 0, 5: 1, 8: 2}[idx]]
                for ti, val in enumerate(order):
                    anims.append(mrg_map[val].animate.set_x(mrg_xs[ti]))
                anims.append(Transform(c_mrg, T(f"Comparisons: {mc}", size=19, color=ACCENT).move_to(c_mrg)))

            self.play(*anims, run_time=0.22 if idx < 10 else 0.10)

            if idx == 8:
                done_m = T("0.35 ms for 10,000 books (105× faster)", size=18, color=ACCENT, weight=BOLD).move_to([3.3, 1.28, 0])
                self.play(FadeIn(done_m), run_time=0.22)

        done_i = T("36.54 ms for 10,000 books", size=18, color=ALERT, weight=BOLD).move_to([-3.3, 1.28, 0])
        self.play(FadeIn(done_i), run_time=0.25)

        twist = T("On already-sorted books, Insertion Sort wins (0.014 ms vs 0.382 ms) because it stops early.", size=19, color=FG).to_edge(DOWN, buff=0.55)
        self.play(FadeIn(twist, shift=UP * 0.12), run_time=0.45)
        self.wait(1.6)


# -----------------------------------------------------------------------------
# WILDCARD: rendered with exactly the same Manim helpers as the original slides.
# -----------------------------------------------------------------------------
class Slide08aTimSortWildcard(Scene):
    def construct(self):
        self.play(FadeIn(header("Wildcard: TimSort")), run_time=0.4)
        sub = T("Reuse existing order: natural runs, binary insertion, then merging.", size=23, color=DIM).move_to([0, 2.35, 0])
        self.play(FadeIn(sub), run_time=0.4)
        steps = VGroup(*[
            VGroup(tile(3.5, 0.85), T(label, size=23, color=ACCENT, weight=BOLD))
            for label in ("Detect natural runs", "Extend short runs", "Merge the runs")
        ]).arrange(RIGHT, buff=0.75).move_to([0, 1.40, 0])
        arrows = VGroup(*[
            Arrow(steps[i].get_right(), steps[i+1].get_left(), buff=0.12, color=LINE_COL, stroke_width=2.2, max_tip_length_to_length_ratio=0.25)
            for i in range(2)
        ])
        self.play(LaggedStart(*[FadeIn(g, shift=UP * 0.12) for g in steps], lag_ratio=0.2), Create(arrows), run_time=1.0)
        demo = T("Small-input example: extend the sorted prefix using binary insertion.", size=20, color=FG).move_to([0, 0.50, 0])
        self.play(FadeIn(demo), run_time=0.4)
        values = [1, 3, 5, 7, 4, 2, 6, 8]
        xs = [-4.2 + i * 1.2 for i in range(8)]
        books = {}
        for i, value in enumerate(values):
            books[value] = VGroup(tile(0.90, 0.68, BG_TILE_HI if i < 4 else BG_TILE), T(str(value), size=25, color=ACCENT if i < 4 else FG)).move_to([xs[i], -0.35, 0])
        status = T("Sorted prefix: 1, 3, 5, 7", size=20, color=ACCENT).move_to([0, -1.35, 0])
        self.play(FadeIn(*books.values(), status), run_time=0.5)
        order = list(values)
        for i in range(4, len(values)):
            key = order[i]
            left, right = 0, i
            while left < right:
                mid = (left + right) // 2
                if key < order[mid]:
                    right = mid
                else:
                    left = mid + 1
            books[key][0].set_fill(ACCENT)
            books[key][1].set_color(BLACK)
            self.play(books[key].animate.shift(UP * 0.25), run_time=0.3)
            order.pop(i)
            order.insert(left, key)
            self.play(*[books[v].animate.set_x(xs[j]) for j, v in enumerate(order)], run_time=0.5)
            new_status = T("Sorted prefix: " + ", ".join(str(v) for v in order[:i+1]), size=20, color=ACCENT).move_to(status)
            self.play(books[key].animate.shift(DOWN * 0.25), Transform(status, new_status), run_time=0.3)
        theory = VGroup(
            T("O(n) on ordered input", size=21, color=ACCENT),
            T("O(n log n) worst case", size=21, color=FG),
            T("Stable, O(n) extra space worst case", size=21, color=DIM),
        ).arrange(RIGHT, buff=0.55).move_to([0, -2.40, 0])
        note = T("Wildcard: Java's built-in object sort. Our Insertion Sort and Merge Sort remain the custom algorithms.", size=17, color=DIM).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(theory, note), run_time=0.5)
        self.wait(2.0)


class Slide08bTimSortRuns(Scene):
    def construct(self):
        self.play(FadeIn(header("TimSort: Reusing Natural Runs")), run_time=0.4)
        phase = T("64 books arrive in four partly ordered batches", size=24, color=FG).move_to([0, 2.25, 0])
        detail = T("OpenJDK minrun = 16 here; all four runs already meet it.", size=18, color=DIM).move_to([0, 1.67, 0])
        self.play(FadeIn(phase, detail), run_time=0.45)
        initial = list(range(33, 49)) + list(range(16, 0, -1)) + list(range(49, 65)) + list(range(17, 33))
        xs = [-5.85 + i * 0.185 for i in range(64)]
        baseline = -1.30
        bars = {}
        for i, value in enumerate(initial):
            height = 0.12 + value * 0.035
            bars[value] = tile(0.14, height, DIM).move_to([xs[i], baseline + height/2, 0])
        axis = Line([xs[0]-0.12, baseline, 0], [xs[-1]+0.12, baseline, 0], color=LINE_COL, stroke_width=1.2)
        labels = VGroup(*[
            T(label, size=18, color=DIM).move_to([sum(xs[start:start+16])/16, -1.72, 0])
            for start, label in [(0, "33 to 48"), (16, "16 down to 1"), (32, "49 to 64"), (48, "17 to 32")]
        ])
        self.play(FadeIn(*bars.values(), labels), Create(axis), run_time=0.6)
        scan = Line([xs[0]-0.08, baseline-0.05, 0], [xs[0]-0.08, 1.20, 0], color=ACCENT, stroke_width=2)
        self.play(Create(scan), run_time=0.2)
        self.play(scan.animate.set_x(xs[-1]+0.08), LaggedStart(*[
            bars[v].animate.set_fill(ALERT if 16 <= i < 32 else ACCENT)
            for i, v in enumerate(initial)
        ], lag_ratio=0.025), Transform(phase, T("Detect ascending runs and one strictly descending run", size=24, color=FG).move_to(phase)), run_time=2.2)
        self.play(FadeOut(scan), run_time=0.2)
        self.wait(0.7)
        normalized = list(range(33,49)) + list(range(1,17)) + list(range(49,65)) + list(range(17,33))
        self.play(Transform(phase, T("Reverse the descending run", size=24, color=ACCENT).move_to(phase)), *[
            bars[v].animate.set_x(xs[normalized.index(v)]).set_fill(ACCENT)
            for v in range(1,17)
        ], Transform(labels[1], T("1 to 16", size=18, color=ACCENT).move_to(labels[1])), run_time=1.2)
        self.wait(0.8)
        pairs = list(range(1,17)) + list(range(33,49)) + list(range(17,33)) + list(range(49,65))
        pair_labels = VGroup(
            T("1 to 16, then 33 to 48", size=18, color=FG).move_to([-3.0, -1.72, 0]),
            T("17 to 32, then 49 to 64", size=18, color=ACCENT).move_to([3.0, -1.72, 0]),
        )
        self.play(Transform(phase, T("Merge adjacent runs into two sorted runs", size=24, color=FG).move_to(phase)), FadeOut(labels), FadeIn(pair_labels), *[
            bars[v].animate.set_x(xs[pairs.index(v)]).set_fill(FG if pairs.index(v) < 32 else ACCENT)
            for v in initial
        ], run_time=1.5)
        self.wait(0.9)
        final_label = T("1 to 64: one sorted catalogue", size=20, color=ACCENT).move_to([0, -1.72, 0])
        self.play(Transform(phase, T("Merge once more: reuse the order already present", size=24, color=ACCENT).move_to(phase)), FadeOut(pair_labels), FadeIn(final_label), *[
            bars[v].animate.set_x(xs[v-1]).set_fill(ACCENT) for v in initial
        ], run_time=1.6)
        takeaway = T("TimSort finds useful order before doing extra sorting work.", size=22, color=FG).move_to([0, -2.65, 0])
        note = T("Teaching trace: adjacent run merges. Full TimSort also manages a run stack and uses galloping.", size=17, color=DIM).to_edge(DOWN, buff=0.40)
        self.play(FadeIn(takeaway, note), run_time=0.5)
        self.wait(2.0)


class Slide08cTimSortStability(Scene):
    def construct(self):
        self.play(FadeIn(header("TimSort: Equal Keys Keep Their Order")), run_time=0.4)
        sub = T("Sort by publication year. Preserve arrival order within each year.", size=23, color=FG).move_to([0, 2.20, 0])
        self.play(FadeIn(sub), run_time=0.4)
        records = [("A",2021),("B",2020),("C",2021),("D",2019),("E",2020),("F",2021),("G",2019),("H",2020)]
        xs = [-5.15 + i * 1.47 for i in range(8)]
        books = {}
        for i, (letter, year) in enumerate(records):
            col = ACCENT if year == 2020 else FG
            bg = tile(1.22, 1.50, BG_TILE)
            name = T("Book " + letter, size=19, color=col).move_to(bg.get_center()+UP*0.45)
            yr = T(str(year), size=24, color=col, weight=BOLD).move_to(bg)
            arrival = T("Arrival " + str(i+1), size=15, color=DIM).move_to(bg.get_center()+DOWN*0.48)
            books[letter] = VGroup(bg,name,yr,arrival).move_to([xs[i], 0.15, 0])
        caption = T("Watch B, E and H: all three were published in 2020.", size=21, color=ACCENT).move_to([0,-1.35,0])
        self.play(LaggedStart(*[FadeIn(b,shift=UP*0.15) for b in books.values()],lag_ratio=0.08),FadeIn(caption),run_time=0.8)
        self.wait(1.0)
        # Stable insertion is also the small-array path of the TimSort implementation.
        order = list(records)
        comparisons = 0
        for i in range(1,len(order)):
            key = order[i]
            left,right=0,i
            while left<right:
                comparisons += 1
                mid=(left+right)//2
                if key[1]<order[mid][1]:right=mid
                else:left=mid+1
            if left==i:continue
            letter=key[0]
            self.play(books[letter].animate.shift(UP*0.35),run_time=0.2)
            order.pop(i);order.insert(left,key)
            self.play(*[books[b[0]].animate.set_x(xs[j]) for j,b in enumerate(order)],run_time=0.65)
            self.play(books[letter].animate.shift(DOWN*0.35),run_time=0.2)
        self.play(Transform(caption,T("B stays before E, and E stays before H.",size=23,color=ACCENT).move_to(caption)),run_time=0.4)
        chain = VGroup(*[T(label,size=26,color=col) for label,col in [("D, G",FG),("B, E, H",ACCENT),("A, C, F",FG)]]).arrange(RIGHT,buff=1.5).move_to([0,-2.30,0])
        note=T("Stable sorting keeps the previous order whenever the chosen keys are equal.",size=19,color=DIM).to_edge(DOWN,buff=0.45)
        self.play(FadeIn(chain,note),run_time=0.5)
        self.wait(2.0)


class Slide08dTimSortBenchmarks(Scene):
    def construct(self):
        import json
        with open(os.path.join(os.path.dirname(__file__), "wildcard_results.json")) as handle:
            data = json.load(handle)
        self.play(FadeIn(header("TimSort: The Measured Wildcard")),run_time=0.4)
        case = T("10,000 books: Random order",size=24,color=FG).move_to([0,2.30,0])
        divider=Line([0,1.70,0],[0,-1.85,0],color=LINE_COL,stroke_width=1.2)
        panel_titles=VGroup(T("Key comparisons",size=23,color=FG,weight=BOLD).move_to([-3.3,1.60,0]),T("Median sort time (ms)",size=23,color=FG,weight=BOLD).move_to([3.3,1.60,0]))
        self.play(FadeIn(case,panel_titles),Create(divider),run_time=0.5)
        row_y=[0.65,-0.40,-1.45]
        labels=VGroup()
        for i,name in enumerate(["Insertion","Merge","TimSort (JDK)"]):
            col=[ALERT,DIM,ACCENT][i]
            for left in [-6.0,0.65]:labels.add(T(name,size=18,color=col).move_to([left,row_y[i]+0.27,0],aligned_edge=LEFT))
        self.play(FadeIn(labels),run_time=0.4)
        displayed=VGroup()
        takeaway=None
        conclusions={
            "Random":"Random input: the custom Merge Sort was faster in this run.",
            "Sorted":"Already sorted: TimSort needs only 9,999 comparisons.",
            "Reverse":"One descending run: reverse it in linear time.",
            "Sorted runs":"Ordered batches: 10,265 TimSort comparisons versus 76,996 for Merge Sort.",
        }
        for order in ["Random","Sorted","Reverse","Sorted runs"]:
            rows=[r for r in data["results"] if r["order"]==order]
            target=VGroup()
            bars=VGroup()
            for field,start,span in [("comparisons",-6.0,5.5),("medianMs",0.65,5.5)]:
                max_value=max(r[field] for r in rows)
                for i,r in enumerate(rows):
                    col=[ALERT,DIM,ACCENT][i]
                    width=max(0.035,span*r[field]/max_value)
                    bar=tile(width,0.14,col,opacity=0.85).move_to([start+width/2,row_y[i]-0.13,0])
                    number=f'{r[field]:,}' if field=="comparisons" else f'{r[field]:.4f}'
                    label=T(number,size=19,color=col).move_to([start+span,row_y[i]+0.27,0],aligned_edge=RIGHT)
                    target.add(label);bars.add(bar)
            next_takeaway=T(conclusions[order],size=21,color=ACCENT if order!="Random" else FG).move_to([0,-2.40,0])
            if displayed.submobjects:
                self.play(FadeOut(displayed),FadeOut(takeaway),run_time=0.25)
            self.play(Transform(case,T("10,000 books: "+order+" order",size=24,color=FG).move_to(case)),FadeIn(target,next_takeaway),LaggedStart(*[GrowFromEdge(bar,LEFT) for bar in bars],lag_ratio=0.08),run_time=0.9)
            displayed=VGroup(target,bars);takeaway=next_takeaway
            if order=="Random":
                method=T("Median of 7 runs.",size=17,color=DIM).to_edge(DOWN,buff=0.42)
                self.play(FadeIn(method),run_time=0.35)
            self.wait(2.0 if order!="Sorted runs" else 3.0)


# -----------------------------------------------------------------------------
# SLIDE 9: FINAL RECOMMENDATION
# -----------------------------------------------------------------------------
class Slide08eLiveDemo(Scene):
    def construct(self):
        self.play(FadeIn(header("Live Demo: Inside the Debugger")), run_time=0.4)
        subtitle = T("Ten books. Real code. Watch each operation.", size=23, color=DIM).move_to([0, 2.35, 0])
        self.play(FadeIn(subtitle), run_time=0.4)
        centers = [-4.35, 0, 4.35]
        panels = VGroup()
        for x, title, line1, line2 in [
            (centers[0], "Structures", "Add, find, remove", "Array, BST and Hash Map"),
            (centers[1], "Search and Sort", "Compare the work", "Linear, Binary, Insertion, Merge"),
            (centers[2], "TimSort and Limits", "Runs and stable order", "Overflow, skew and collisions"),
        ]:
            bg = tile(4.05, 2.70).move_to([x, 0.40, 0])
            title_text = T(title, size=24, color=ACCENT, weight=BOLD).move_to([x, 1.30, 0])
            main_text = T(line1, size=20, color=FG).move_to([x, -0.30, 0])
            detail_text = T(line2, size=16, color=DIM).move_to([x, -0.68, 0])
            panels.add(VGroup(bg, title_text, main_text, detail_text))
        self.play(LaggedStart(*[FadeIn(p, shift=UP*0.15) for p in panels], lag_ratio=0.15), run_time=0.8)
        records = VGroup(*[
            VGroup(tile(0.74,0.48,BG_TILE_HI),T(str(value),size=17))
            for value in [105,104,110]
        ]).arrange(RIGHT,buff=0.12).move_to([centers[0],0.45,0])
        sort_bars = {}
        sort_xs = [-0.75,0,0.75]
        for i,value in enumerate([3,1,2]):
            height=0.22*value
            sort_bars[value]=tile(0.45,height,ACCENT).move_to([sort_xs[i],0.10+height/2,0])
        chain = VGroup(*[VGroup(tile(0.60,0.48,BG_TILE_HI),T(letter,size=18,color=ACCENT)) for letter in ["B","E","H"]]).arrange(RIGHT,buff=0.25).move_to([centers[2],0.45,0])
        self.play(FadeIn(records,chain),*[GrowFromEdge(b,DOWN) for b in sort_bars.values()],run_time=0.5)
        self.play(records[1][0].animate.set_fill(ACCENT),records[1][1].animate.set_color(BLACK),*[b.animate.set_x(sort_xs[value-1]) for value,b in sort_bars.items()],run_time=0.8)
        flow = VGroup(*[T(label,size=22,color=FG) for label in ["Breakpoint","Step into","Inspect variables"]]).arrange(RIGHT,buff=1.25).move_to([0,-1.75,0])
        arrows=VGroup(*[Arrow(flow[i].get_right(),flow[i+1].get_left(),buff=0.15,color=LINE_COL,stroke_width=2,max_tip_length_to_length_ratio=0.22) for i in range(2)])
        self.play(FadeIn(flow),Create(arrows),run_time=0.6)
        filename=T("Demo.java",size=25,color=ACCENT,weight=BOLD).move_to([0,-2.65,0])
        footer=T("Set a breakpoint. Step through the actual implementation.",size=19,color=DIM).to_edge(DOWN,buff=0.42)
        self.play(FadeIn(filename,footer),run_time=0.4)
        self.wait(2.0)


class Slide09Recommendation(Scene):
    def construct(self):
        h = header("Our Recommendation for Riverside Library")
        self.play(FadeIn(h), run_time=0.4)

        recs = [
            ("DATA STRUCTURE", "Hash Map", "43× faster lookups than Array", "234× faster removals than Array"),
            ("SEARCH", "Binary Search", "At most 14 checks for 10k books", "714× fewer checks than Linear"),
            ("SORT", "Merge Sort", "105× faster on reverse-ordered data", "Predictable O(n log n) speed"),
        ]
        cols = VGroup()
        for k, v, d1, d2 in recs:
            bg = tile(4.05, 2.55, BG_TILE)
            k_t = T(k, size=15, color=DIM, weight=BOLD).move_to(bg.get_top() + DOWN * 0.45)
            v_t = T(v, size=33, color=ACCENT, weight=BOLD).move_to(bg.get_center() + UP * 0.18)
            d_grp = VGroup(T(d1, size=16, color=FG), T(d2, size=16, color=DIM)).arrange(DOWN, buff=0.10).move_to(bg.get_bottom() + UP * 0.58)
            cols.add(VGroup(bg, k_t, v_t, d_grp))

        cols.arrange(RIGHT, buff=0.30).move_to([0, 0.55, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cols], lag_ratio=0.15), run_time=0.85)

        wildcard = T("Wildcard: TimSort reuses ordered batches; Merge Sort remains our custom baseline.", size=17, color=ACCENT).move_to([0, -1.08, 0])
        self.play(FadeIn(wildcard), run_time=0.4)
        rule = Line(LEFT * 6.1, RIGHT * 6.1, color=LINE_COL, stroke_width=1.2).move_to([0, -1.45, 0])
        lim_lbl = T("When to switch", size=21, color=ALERT, weight=BOLD).move_to([0, -2.02, 0])
        lim_txt = T("If Riverside Library needs range searches (books #2000 to #3000) or grows across branches,", size=18, color=FG)
        lim_txt2 = T("switch from an in-memory Hash Map to a Balanced Tree or B-Tree database.", size=18, color=DIM)
        lim_grp = VGroup(lim_txt, lim_txt2).arrange(DOWN, buff=0.10).move_to([0, -2.72, 0])
        self.play(Create(rule), FadeIn(lim_lbl, lim_grp), run_time=0.6)
        self.wait(1.6)


# -----------------------------------------------------------------------------
# SLIDE 10: WHAT WE LEARNED & Q&A
# -----------------------------------------------------------------------------
class Slide10LearnedQA(Scene):
    def construct(self):
        h = header("What We Learned")
        self.play(FadeIn(h), run_time=0.4)

        items = [
            ("Surprise", "Insertion Sort beat Merge Sort on sorted books (0.014 vs 0.382 ms) by stopping early."),
            ("Bug Fixed", "Our recursive BST crashed on 10,000 sorted books, so we rewrote it using loops."),
            ("Next Step", "Make Hash Map resize its buckets automatically as the library catalogue grows."),
        ]
        rows = VGroup()
        for label, body in items:
            l = T(label, size=23, color=ACCENT, weight=BOLD)
            b = T(body, size=19, color=FG)
            l.move_to([-5.6, 0, 0], aligned_edge=LEFT)
            b.move_to([-3.45, 0, 0], aligned_edge=LEFT)
            rows.add(VGroup(l, b))

        rows.arrange(DOWN, buff=0.65, aligned_edge=LEFT).move_to([0, 0.65, 0])
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in rows], lag_ratio=0.2), run_time=0.9)

        rule = Line(LEFT * 2.5, RIGHT * 2.5, color=LINE_COL, stroke_width=1.4).move_to([0, -1.50, 0])
        qa1 = T("Thank You", size=34, color=FG, weight=BOLD)
        qa2 = T("Any Questions?", size=26, color=ACCENT)
        qa = VGroup(qa1, qa2).arrange(DOWN, buff=0.14).move_to([0, -2.45, 0])
        self.play(Create(rule), FadeIn(qa, shift=UP * 0.15), run_time=0.6)
        self.wait(2.0)


# -----------------------------------------------------------------------------
# FINAL SLIDE: a personal thank-you to the creator of the wildcard algorithm.
# -----------------------------------------------------------------------------
class Slide11ThankYouTim(Scene):
    def construct(self):
        self.play(FadeIn(header("Thank You, Tim")), run_time=0.5)
        photo_path = os.path.join(os.path.dirname(__file__), "assets", "tim-peters-pycon-2005.jpg")
        photo = ImageMobject(photo_path).set_width(5.5).move_to([-3.35, 0.20, 0])
        name = T("Tim Peters", size=38, color=ACCENT, weight=BOLD).move_to([3.10, 1.65, 0])
        role = T("Creator of TimSort", size=25, color=FG).move_to([3.10, 0.85, 0])
        thanks = VGroup(
            T("For helping us see the order", size=22, color=FG),
            T("already in our data.", size=22, color=DIM),
        ).arrange(DOWN, buff=0.18).move_to([3.10, -0.20, 0])
        self.play(FadeIn(photo, shift=UP*0.12), Write(name), run_time=1.0)
        self.play(FadeIn(role, thanks), run_time=0.6)
        values = [4, 3, 2, 1, 8, 7, 6, 5]
        xs = [1.25 + i*0.53 for i in range(8)]
        bars = {}
        for i, value in enumerate(values):
            height = 0.10 + value*0.13
            bars[value] = tile(0.36, height, ACCENT).move_to([xs[i], -2.10+height/2, 0])
        self.play(LaggedStart(*[GrowFromEdge(bar, DOWN) for bar in bars.values()], lag_ratio=0.08), run_time=0.7)
        self.play(*[bar.animate.set_x(xs[value-1]) for value, bar in bars.items()], run_time=1.1)
        credit = T("Photo source: PyCon US Blog, post by Jeremy Hylton, March 2005.", size=15, color=DIM).to_edge(DOWN, buff=0.42)
        self.play(FadeIn(credit), run_time=0.4)
        self.wait(3.0)
