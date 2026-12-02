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
            ("2 Sort Algorithms", "Insertion and Merge Sort"),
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
        self.play(FadeIn(header("BST: Sorted Input")), run_time=0.4)
        divider = Line([0, 1.15, 0], [0, -3.0, 0], color=LINE_COL, stroke_width=1.2)
        labels = VGroup(
            T("Mixed order", size=25, color=ACCENT).move_to([-3.4, 2.35, 0]),
            T("Sorted order", size=25, color=ALERT).move_to([3.4, 2.35, 0]),
        )
        self.play(FadeIn(labels), Create(divider), run_time=0.4)

        mixed = [104, 102, 106, 101, 103, 105, 107]
        ordered = list(range(101, 108))
        input_rows = []
        for cx, values in [(-3.4, mixed), (3.4, ordered)]:
            row = VGroup(*[
                VGroup(tile(0.58, 0.35), T(str(v), size=14)) for v in values
            ]).arrange(RIGHT, buff=0.08).move_to([cx, 1.70, 0])
            input_rows.append(row)
        self.play(FadeIn(*input_rows), run_time=0.4)

        left_positions = {
            104: [-3.4, 0.90, 0],
            102: [-4.7, -0.05, 0], 106: [-2.1, -0.05, 0],
            101: [-5.35, -1.0, 0], 103: [-4.05, -1.0, 0],
            105: [-2.75, -1.0, 0], 107: [-1.45, -1.0, 0],
        }
        parents = {102:104, 106:104, 101:102, 103:102, 105:106, 107:106}
        left_nodes, right_nodes = {}, {}
        left_edges, right_edges = {}, {}
        heights = [
            T("Height: 0", size=21, color=DIM).move_to([-3.4, -2.15, 0]),
            T("Height: 0", size=21, color=DIM).move_to([3.4, -2.15, 0]),
        ]
        self.play(FadeIn(*heights), run_time=0.3)

        for i, value in enumerate(mixed):
            left_node = VGroup(tile(0.70, 0.43), T(str(value), size=18)).move_to(left_positions[value]).set_z_index(2)
            right_value = ordered[i]
            right_pos = [1.25 + i*0.67, 0.92 - i*0.43, 0]
            right_node = VGroup(tile(0.65, 0.39), T(str(right_value), size=17)).move_to(right_pos).set_z_index(2)
            left_nodes[value] = left_node
            right_nodes[right_value] = right_node
            animations = [FadeIn(left_node), FadeIn(right_node)]
            if i:
                left_edge = Line(left_positions[parents[value]], left_positions[value], color=LINE_COL, stroke_width=2).set_z_index(0)
                right_edge = Line(right_nodes[ordered[i-1]].get_center(), right_pos, color=LINE_COL, stroke_width=2).set_z_index(0)
                left_edges[value] = left_edge
                right_edges[right_value] = right_edge
                animations.extend([Create(left_edge), Create(right_edge)])
            left_height = 1 if i == 0 else 2 if i < 3 else 3
            animations.extend([
                input_rows[0][i][0].animate.set_fill(ACCENT),
                input_rows[0][i][1].animate.set_color(BLACK),
                input_rows[1][i][0].animate.set_fill(ALERT),
                input_rows[1][i][1].animate.set_color(BLACK),
                Transform(heights[0], T(f"Height: {left_height}", size=21, color=ACCENT).move_to(heights[0])),
                Transform(heights[1], T(f"Height: {i+1}", size=21, color=ALERT).move_to(heights[1])),
            ])
            self.play(*animations, run_time=0.48)
        self.wait(0.6)

        query = T("Find #107", size=24, color=FG).move_to([0, 1.70, 0])
        checks = [
            T("Checks: 0", size=23, color=ACCENT).move_to([-3.4, -2.70, 0]),
            T("Checks: 0", size=23, color=ALERT).move_to([3.4, -2.70, 0]),
        ]
        self.play(FadeOut(*input_rows), FadeIn(query, *checks), run_time=0.4)
        left_path = [104, 106, 107]
        for i in range(7):
            value = ordered[i]
            animations = [
                right_nodes[value][0].animate.set_fill(ALERT),
                right_nodes[value][1].animate.set_color(BLACK),
                Transform(checks[1], T(f"Checks: {i+1}", size=23, color=ALERT).move_to(checks[1])),
            ]
            if i:
                animations.append(right_edges[value].animate.set_color(ALERT))
            if i < len(left_path):
                left_value = left_path[i]
                animations.extend([
                    left_nodes[left_value][0].animate.set_fill(ACCENT),
                    left_nodes[left_value][1].animate.set_color(BLACK),
                    Transform(checks[0], T(f"Checks: {i+1}", size=23, color=ACCENT).move_to(checks[0])),
                ])
                if i:
                    animations.append(left_edges[left_value].animate.set_color(ACCENT))
            self.play(*animations, run_time=0.42)
        complexity = VGroup(
            T("O(log n) average", size=21, color=ACCENT).move_to([-3.4, -3.20, 0]),
            T("O(n) worst case", size=21, color=ALERT).move_to([3.4, -3.20, 0]),
        )
        measured = T("Measured at 10,000 books: 179× slower", size=17, color=DIM).to_edge(DOWN, buff=0.20)
        self.play(FadeIn(complexity, measured), run_time=0.4)
        self.wait(2.0)


class Slide06bHashCollisions(Scene):
    def construct(self):
        self.play(FadeIn(header("Hash Map: Colliding Keys")), run_time=0.4)
        formula = T("key % 7", size=27, color=FG).move_to([0, 2.30, 0])
        buckets = VGroup(*[
            VGroup(tile(0.85, 0.40), T(f"[{i}]", size=18, color=DIM)).move_to([-5.4, 1.10-i*0.46, 0])
            for i in range(7)
        ])
        chain_count = T("Chain: 0", size=24, color=DIM).move_to([0, -2.25, 0])
        self.play(FadeIn(formula, buckets, chain_count), run_time=0.5)

        nodes = []
        def make_arrows():
            if not nodes:
                return VGroup()
            points = [(buckets[0], nodes[0])]
            points.extend(zip(nodes, nodes[1:]))
            return VGroup(*[
                Arrow(a.get_right(), b.get_left(), buff=0.07, color=ALERT, stroke_width=2.2, max_tip_length_to_length_ratio=0.25)
                for a, b in points
            ])
        arrows = always_redraw(make_arrows)
        self.add(arrows)

        for value in [7, 14, 21, 28, 35, 42]:
            self.play(Transform(formula, T(f"{value} % 7 = 0", size=27, color=ALERT).move_to(formula)), run_time=0.3)
            new_node = VGroup(tile(1.05, 0.62, BG_TILE_HI), T(str(value), size=24, color=FG)).move_to([-3.85, 1.95, 0]).set_z_index(2)
            self.play(FadeIn(new_node), run_time=0.2)
            nodes.insert(0, new_node)
            self.play(*[
                node.animate.move_to([-3.85+i*1.48, 1.10, 0]) for i, node in enumerate(nodes)
            ], buckets[0][0].animate.set_fill("#3B1615"), buckets[0][1].animate.set_color(ALERT), Transform(chain_count, T(f"Chain: {len(nodes)}", size=24, color=ALERT).move_to(chain_count)), run_time=0.6)
        self.wait(0.6)

        checks = T("Checks: 0", size=24, color=ALERT).move_to([0, -2.85, 0])
        self.play(Transform(formula, T("Find #7", size=27, color=FG).move_to(formula)), FadeIn(checks), run_time=0.4)
        for i, node in enumerate(nodes):
            self.play(node[0].animate.set_fill(ACCENT if i == len(nodes)-1 else ALERT), node[1].animate.set_color(BLACK), Transform(checks, T(f"Checks: {i+1}", size=24, color=ALERT).move_to(checks)), run_time=0.45)
        complexity = T("O(1) average → O(n) worst case", size=21, color=FG).move_to([0, -3.35, 0])
        measured = T("Measured at 10,000 books: 287× slower", size=17, color=DIM).to_edge(DOWN, buff=0.20)
        self.play(FadeIn(complexity, measured), run_time=0.4)
        self.wait(2.0)


class Slide06cArrayCapacity(Scene):
    def construct(self):
        self.play(FadeIn(header("Array: Full Capacity")), run_time=0.4)
        count = T("Stored: 0 / 5", size=27, color=FG).move_to([0, 2.30, 0])
        xs = [-4.4, -2.2, 0, 2.2, 4.4]
        slots = VGroup(*[tile(1.65, 1.0).move_to([x, 0, 0]) for x in xs])
        indices = VGroup(*[T(str(i), size=17, color=DIM).move_to([x, -0.80, 0]) for i, x in enumerate(xs)])
        self.play(FadeIn(count, slots, indices), run_time=0.5)
        books = {}
        for i, value in enumerate(range(101,106)):
            book = VGroup(tile(1.65, 1.0, ACCENT), T(str(value), size=28, color=BLACK)).move_to([0, 1.45, 0])
            books[value] = book
            self.play(FadeIn(book), run_time=0.2)
            self.play(book.animate.move_to([xs[i], 0, 0]), Transform(count, T(f"Stored: {i+1} / 5", size=27, color=FG).move_to(count)), run_time=0.45)

        pending = VGroup(tile(1.25, 0.85, BG_TILE_HI), T("106", size=25, color=FG)).move_to([0,1.45,0])
        result = T("add(106)", size=27, color=FG).move_to([0,-1.85,0])
        self.play(FadeIn(pending, result), run_time=0.3)
        self.play(pending.animate.move_to([5.95,0,0]), run_time=0.6)
        rejected = Cross(pending, stroke_color=ALERT, stroke_width=4)
        self.play(Create(rejected), Transform(result,T("add(106) → false",size=27,color=ALERT).move_to(result)), run_time=0.5)
        self.wait(1.0)

        self.play(FadeOut(rejected),pending.animate.move_to([0,1.45,0]),Transform(result,T("remove(102)",size=27,color=FG).move_to(result)),books[102][0].animate.set_fill(ALERT), run_time=0.5)
        self.play(FadeOut(books[102]), run_time=0.35)
        shift_note = T("Shift left",size=22,color=DIM).move_to([0,-2.65,0])
        self.play(FadeIn(shift_note), *[books[value].animate.set_x(xs[value-102]) for value in [103,104,105]],Transform(count,T("Stored: 4 / 5",size=27,color=FG).move_to(count)),run_time=0.9)
        self.wait(0.5)
        self.play(FadeOut(shift_note),pending.animate.move_to([xs[-1],0,0]),run_time=0.6)
        self.play(pending[0].animate.set_fill(ACCENT).stretch_to_fit_width(1.65).stretch_to_fit_height(1.0), pending[1].animate.set_color(BLACK),Transform(count,T("Stored: 5 / 5",size=27,color=FG).move_to(count)),Transform(result,T("add(106) → true",size=27,color=ACCENT).move_to(result)),run_time=0.5)
        complexity = T("Remove: O(n) shift    Append: O(1)",size=21,color=DIM).move_to([0,-3.15,0])
        self.play(FadeIn(complexity),run_time=0.4)
        self.wait(2.0)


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
# LIVE DEMO: a short visual cue to switch to the Java debugger.
# -----------------------------------------------------------------------------
class Slide08eLiveDemo(Scene):
    def construct(self):
        self.play(FadeIn(header("Live Demo")), run_time=0.4)
        values = [105, 102, 108, 101, 110, 104, 107, 103, 109, 106]
        xs = [(i - 4.5) * 1.12 for i in range(10)]
        books = {
            value: VGroup(tile(0.94, 0.78), T(str(value), size=25)).move_to([xs[i], 0, 0])
            for i, value in enumerate(values)
        }
        self.play(LaggedStart(*[FadeIn(book, shift=UP*0.15) for book in books.values()], lag_ratio=0.08), run_time=0.9)
        self.wait(0.4)
        self.play(*[books[value].animate.set_x(xs[i]) for i, value in enumerate(sorted(values))], run_time=1.0)
        self.play(books[104][0].animate.set_fill(ACCENT), books[104][1].animate.set_color(BLACK), run_time=0.4)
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
