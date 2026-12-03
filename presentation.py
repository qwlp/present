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
# Gruvbox Soft Light Aesthetic in 4K UHD (3840x2160)
# Warm parchment canvas, Computer Modern font, ZERO colored borders
# -----------------------------------------------------------------------------
config.background_color = "#F2E5BC"
config.frame_rate = 60
config.pixel_width = 3840
config.pixel_height = 2160

BG_TILE = "#EBDBB2"
BG_TILE_HI = "#D5C4A1"
BG_ALERT = "#ECD0C0"
BG_ACCENT = "#D5E2DE"
FG = "#3C3836"
DIM = "#665C54"       # Muted warm brown for classroom projector legibility
ACCENT = "#076678"    # Gruvbox faded blue
ALERT = "#9D0006"     # Gruvbox faded red (sparingly for slow / broken cases)
ON_ACCENT = "#FBF1C7" # Warm light text on solid ACCENT / ALERT / FG tiles
LINE_COL = "#A89984"
BAR_LOW = "#D5C4A1"
BAR_MID = "#BDAE93"
BAR_HIGH = "#A89984"
BAR_SORT = "#7C6F64"


def T(s, size=26, color=FG, weight=NORMAL, slant=NORMAL):
    """Computer Modern (Latin Modern Roman) Text helper."""
    return Text(s, font=FONT, font_size=size, color=color, weight=weight, slant=slant)


def tile(w, h, fill=BG_TILE, opacity=1.0):
    """Borderless flat rectangle (zero stroke)."""
    return Rectangle(width=w, height=h, fill_color=fill, fill_opacity=opacity, stroke_width=0)


def header(title):
    return T(title, size=36, color=FG, weight=BOLD).to_edge(UP, buff=0.42).to_edge(LEFT, buff=0.72)


# -----------------------------------------------------------------------------
# SLIDE 1: COVER
# -----------------------------------------------------------------------------
class Slide01Cover(Scene):
    def construct(self):
        title = T("Riverside Library", size=68, color=FG, weight=BOLD).shift(UP * 0.45)
        meta1 = T("Group 1, CTEC2711 Data Structures and Algorithms", size=19, color=DIM)
        meta2 = T("De Montfort University Cambodia", size=18, color=DIM)
        members = T("Sokpiseth Thin, Panya Phal, Phirom Sean", size=18, color=FG)
        meta = VGroup(meta1, meta2, members).arrange(DOWN, buff=0.10).to_edge(DOWN, buff=0.65)

        self.play(Write(title), run_time=0.9)
        self.play(FadeIn(meta, shift=UP * 0.15), run_time=0.7)
        self.wait(1.5)


# -----------------------------------------------------------------------------
# SLIDE 2: WHAT WE ARE DOING
# -----------------------------------------------------------------------------
class Slide02Problem(Scene):
    def construct(self):
        h = header("What We Are Doing")
        self.play(FadeIn(h), run_time=0.4)

        # Top row: Visual Book record -> Catalogue scale bars (in custom Java)
        top_y = 1.50

        rec_bg = tile(5.75, 1.38, fill=BG_TILE).move_to([-3.50, top_y, 0])
        rec_lbl = T("Book Record", size=15, color=DIM).next_to(rec_bg, UP, buff=0.14, aligned_edge=LEFT)
        f_id = VGroup(
            VGroup(tile(1.06, 0.56, BG_ACCENT), T("#104", size=19, color=ACCENT, weight=BOLD)),
            T("number", size=13, color=DIM),
        ).arrange(DOWN, buff=0.09)
        f_title = VGroup(
            VGroup(tile(2.68, 0.56, BG_TILE_HI), T('"Red Team Ready"', size=18, color=FG)),
            T("title", size=13, color=DIM),
        ).arrange(DOWN, buff=0.09)
        f_year = VGroup(
            VGroup(tile(1.00, 0.56, BG_TILE_HI), T("2026", size=19, color=FG)),
            T("year", size=13, color=DIM),
        ).arrange(DOWN, buff=0.09)
        rec_fields = VGroup(f_id, f_title, f_year).arrange(RIGHT, buff=0.22).move_to(rec_bg.get_center() + DOWN * 0.04)
        rec_card = VGroup(rec_bg, rec_lbl, rec_fields)

        scale_bg = tile(5.75, 1.38, fill=BG_TILE).move_to([3.50, top_y, 0])
        scale_lbl = T("Tested in Custom Java", size=15, color=DIM).next_to(scale_bg, UP, buff=0.14, aligned_edge=LEFT)

        base_y = scale_bg.get_bottom()[1] + 0.42
        bar_specs = [
            (1.90, 0.22, BAR_LOW, "100", DIM, NORMAL),
            (3.50, 0.48, BAR_HIGH, "1,000", DIM, NORMAL),
            (5.10, 0.80, ACCENT, "10,000", ACCENT, BOLD),
        ]
        bars = VGroup()
        bar_lbls = VGroup()
        for bx, bh, col, txt, tcol, w in bar_specs:
            b = tile(0.94, bh, col).move_to([bx, base_y + bh / 2, 0])
            l = T(txt, size=14, color=tcol, weight=w).move_to([bx, base_y - 0.20, 0])
            bars.add(b)
            bar_lbls.add(l)
        scale_card = VGroup(scale_bg, scale_lbl, bar_lbls)

        flow_arrow = Arrow(
            rec_bg.get_right() + RIGHT * 0.20,
            scale_bg.get_left() + LEFT * 0.20,
            buff=0, color=DIM, stroke_width=2.4, max_tip_length_to_length_ratio=0.26,
        )

        self.play(FadeIn(rec_card, scale_card, shift=UP * 0.12), Create(flow_arrow), run_time=0.65)
        self.play(
            LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.16),
            run_time=0.65,
        )

        # Middle row: 3 graphic pillar cards
        card_y = -0.85
        card_xs = [-4.35, 0.0, 4.35]

        # Card 1: 3 Data Structures (mini Array + BST + Hash Map)
        c1_bg = tile(4.05, 2.28, fill=BG_TILE).move_to([card_xs[0], card_y, 0])
        c1_title = T("3 Structures", size=23, color=ACCENT, weight=BOLD).move_to(c1_bg.get_top() + DOWN * 0.36)
        c1_sub = T("Array, BST, Hash Map", size=16, color=FG).move_to(c1_bg.get_bottom() + UP * 0.34)

        mini_arr = VGroup(*[tile(0.26, 0.26, BAR_HIGH) for _ in range(3)]).arrange(RIGHT, buff=0.05)
        mini_arr.move_to([card_xs[0] - 1.18, card_y, 0])

        bst_r = [card_xs[0], card_y + 0.24, 0]
        bst_l = [card_xs[0] - 0.34, card_y - 0.20, 0]
        bst_rr = [card_xs[0] + 0.34, card_y - 0.20, 0]
        mini_bst = VGroup(
            Line(bst_r, bst_l, color=LINE_COL, stroke_width=2.0),
            Line(bst_r, bst_rr, color=LINE_COL, stroke_width=2.0),
            Dot(bst_r, radius=0.09, color=FG),
            Dot(bst_l, radius=0.09, color=DIM),
            Dot(bst_rr, radius=0.09, color=DIM),
        )

        mh_k = VGroup(tile(0.32, 0.26, BAR_LOW), T("h", size=14, color=ACCENT, weight=BOLD))
        mh_b = tile(0.30, 0.26, ACCENT)
        mh_a = Arrow(ORIGIN, RIGHT * 0.38, buff=0, color=ACCENT, stroke_width=2.2, max_tip_length_to_length_ratio=0.38)
        mini_map = VGroup(mh_k, mh_a, mh_b).arrange(RIGHT, buff=0.08).move_to([card_xs[0] + 1.15, card_y, 0])

        card1 = VGroup(c1_bg, c1_title, mini_arr, mini_bst, mini_map, c1_sub)

        # Card 2: 2 Searches (Linear scan vs Binary halving)
        c2_bg = tile(4.05, 2.28, fill=BG_TILE).move_to([card_xs[1], card_y, 0])
        c2_title = T("2 Searches", size=23, color=ACCENT, weight=BOLD).move_to(c2_bg.get_top() + DOWN * 0.36)
        c2_sub = T("Linear & Binary", size=16, color=FG).move_to(c2_bg.get_bottom() + UP * 0.34)

        lin_row = VGroup(*[
            tile(0.34, 0.24, ALERT if i == 5 else (BAR_MID if i < 5 else BG_TILE_HI), opacity=0.95 if i <= 5 else 0.45)
            for i in range(7)
        ]).arrange(RIGHT, buff=0.06)
        bin_row = VGroup(*[
            tile(0.34, 0.24, ACCENT if i == 5 else BAR_MID, opacity=1.0 if i == 5 else (0.25 if i < 4 else 0.72))
            for i in range(7)
        ]).arrange(RIGHT, buff=0.06)
        search_gfx = VGroup(lin_row, bin_row).arrange(DOWN, buff=0.22).move_to([card_xs[1], card_y, 0])

        card2 = VGroup(c2_bg, c2_title, search_gfx, c2_sub)

        # Card 3: 2 Sorts (Unsorted bars -> Sorted bars)
        c3_bg = tile(4.05, 2.28, fill=BG_TILE).move_to([card_xs[2], card_y, 0])
        c3_title = T("2 Sorts", size=23, color=ACCENT, weight=BOLD).move_to(c3_bg.get_top() + DOWN * 0.36)
        c3_sub = T("Insertion & Merge", size=16, color=FG).move_to(c3_bg.get_bottom() + UP * 0.34)

        def mini_bars(heights, col, op=1.0):
            grp = VGroup()
            for idx, hv in enumerate(heights):
                bh = 0.14 * hv
                grp.add(tile(0.16, bh, col, opacity=op).move_to([idx * 0.22, bh / 2, 0]))
            return grp

        b_unsorted = mini_bars([4, 2, 5, 1, 3], ALERT, op=0.88)
        b_arrow = Arrow(ORIGIN, RIGHT * 0.45, buff=0, color=DIM, stroke_width=2.2, max_tip_length_to_length_ratio=0.35)
        b_sorted = mini_bars([1, 2, 3, 4, 5], ACCENT, op=0.95)
        sort_gfx = VGroup(b_unsorted, b_arrow, b_sorted).arrange(RIGHT, buff=0.26, aligned_edge=DOWN)
        b_arrow.set_y(b_sorted.get_center()[1])
        sort_gfx.move_to([card_xs[2], card_y + 0.02, 0])

        card3 = VGroup(c3_bg, c3_title, sort_gfx, c3_sub)

        self.play(
            LaggedStart(
                FadeIn(card1, shift=UP * 0.16),
                FadeIn(card2, shift=UP * 0.16),
                FadeIn(card3, shift=UP * 0.16),
                lag_ratio=0.15,
            ),
            run_time=0.85,
        )

        # Bottom visual callout
        key_pill = VGroup(tile(0.95, 0.44, BG_ACCENT), T("#104", size=18, color=ACCENT, weight=BOLD))
        key_arr = Arrow(ORIGIN, RIGHT * 0.48, buff=0, color=ACCENT, stroke_width=2.4, max_tip_length_to_length_ratio=0.36)
        focus = VGroup(
            T("Main desk task:", size=20, color=DIM),
            key_pill,
            key_arr,
            T("Find book by number", size=21, color=ACCENT, weight=BOLD),
        ).arrange(RIGHT, buff=0.20).to_edge(DOWN, buff=0.58)
        self.play(FadeIn(focus, shift=UP * 0.12), run_time=0.45)
        self.wait(1.6)


# -----------------------------------------------------------------------------
# SLIDE 3: THREE STRUCTURES BUILT FROM SCRATCH
# -----------------------------------------------------------------------------
class Slide03Structures(Scene):
    def construct(self):
        h = header("Three Structures We Built")
        self.play(FadeIn(h), run_time=0.4)

        xs = [-4.35, 0.0, 4.35]

        # 1. Array
        t1 = T("Array", size=28, color=FG, weight=BOLD).move_to([xs[0], 1.70, 0])
        arr_boxes = VGroup(*[
            VGroup(tile(0.62, 0.52, BG_TILE), T(str(v), size=17, color=FG))
            for v in [101, 108, 103, 104]
        ]).arrange(RIGHT, buff=0.08).move_to([xs[0], 0.50, 0])
        b1 = VGroup(
            T("Add: O(1) at the end", size=19, color=DIM),
            T("Find: O(n) linear scan", size=19, color=ALERT),
            T("Remove: O(n) shifts left", size=19, color=ALERT),
            T("Trade-off: compact, fixed size", size=16, color=DIM),
        ).arrange(DOWN, buff=0.15).move_to([xs[0], -1.25, 0])

        # 2. BST
        t2 = T("Binary Search Tree", size=28, color=FG, weight=BOLD).move_to([xs[1], 1.70, 0])
        p_root = [xs[1], 0.95, 0]
        p_l = [xs[1] - 0.95, 0.10, 0]
        p_r = [xs[1] + 0.95, 0.10, 0]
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
            T("Trade-off: sorted order, node pointers", size=16, color=DIM),
        ).arrange(DOWN, buff=0.15).move_to([xs[1], -1.25, 0])

        # 3. Hash Map
        t3 = T("Hash Map", size=28, color=ACCENT, weight=BOLD).move_to([xs[2], 1.70, 0])
        hk = VGroup(tile(1.15, 0.46, BG_TILE_HI), T("h(104)", size=17, color=ACCENT)).move_to([xs[2] - 0.95, 0.50, 0])
        hb = VGroup(tile(0.75, 0.46, BG_ACCENT, opacity=1.0), T("104", size=17, color=ACCENT, weight=BOLD)).move_to([xs[2] + 0.95, 0.50, 0])
        ha = Arrow(hk.get_right(), hb.get_left(), buff=0.1, color=ACCENT, stroke_width=2.2, max_tip_length_to_length_ratio=0.28)
        map_fig = VGroup(hk, ha, hb)
        b3 = VGroup(
            T("Add: O(1) direct bucket", size=19, color=ACCENT),
            T("Find: O(1) direct lookup", size=19, color=ACCENT),
            T("Remove: O(1) direct delete", size=19, color=ACCENT),
            T("Trade-off: unordered, extra bucket array", size=16, color=DIM),
        ).arrange(DOWN, buff=0.15).move_to([xs[2], -1.25, 0])

        self.play(
            LaggedStart(
                FadeIn(t1, arr_boxes, b1, shift=UP * 0.15),
                FadeIn(t2, bst_fig, b2, shift=UP * 0.15),
                FadeIn(t3, map_fig, b3, shift=UP * 0.15),
                lag_ratio=0.18,
            ),
            run_time=1.0,
        )

        foot = T(
            "All three passed our 10-book verification test (add, find, remove, display). Walked through live in Demo.java.",
            size=17, color=DIM,
        ).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(foot), run_time=0.4)
        self.wait(1.5)


# -----------------------------------------------------------------------------
# SLIDE 4: LOOKUP RACE ANIMATION (Find #104)
# -----------------------------------------------------------------------------
class Slide04LookupRace(Scene):
    def construct(self):
        h = header("How Each Structure Finds Book #104")
        self.play(FadeIn(h), run_time=0.4)

        lbl_arr = VGroup(T("Array", size=24, weight=BOLD), T("O(n)", size=17, color=DIM)).arrange(DOWN, aligned_edge=LEFT, buff=0.05).move_to([-5.95, 1.55, 0], aligned_edge=LEFT)
        lbl_bst = VGroup(T("BST", size=24, weight=BOLD), T("O(log n)", size=17, color=DIM)).arrange(DOWN, aligned_edge=LEFT, buff=0.05).move_to([-5.95, -0.35, 0], aligned_edge=LEFT)
        lbl_map = VGroup(T("Hash Map", size=24, color=ACCENT, weight=BOLD), T("O(1)", size=17, color=DIM)).arrange(DOWN, aligned_edge=LEFT, buff=0.05).move_to([-5.95, -2.55, 0], aligned_edge=LEFT)

        arr_vals = [101, 108, 103, 109, 102, 107, 105, 104]
        arr_cells = VGroup()
        for i, v in enumerate(arr_vals):
            arr_cells.add(VGroup(tile(0.72, 0.58, BG_TILE), T(str(v), size=19, color=FG)).move_to([-3.25 + i * 0.80, 1.55, 0]))

        bst_pos = {
            105: [-0.25, 0.35, 0],
            102: [-1.70, -0.38, 0],
            108: [1.20, -0.38, 0],
            101: [-2.45, -1.10, 0],
            104: [-0.95, -1.10, 0],
            107: [0.45, -1.10, 0],
            109: [1.95, -1.10, 0],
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

        hash_fn = VGroup(tile(2.15, 0.58, BG_TILE_HI), T("hash(104) = 4", size=19, color=ACCENT)).move_to([-2.55, -2.55, 0])
        buckets = VGroup()
        b_vals = {0: "100", 1: "101", 2: "", 3: "103", 4: "104", 5: "105"}
        for b in range(6):
            box = tile(0.66, 0.56, BG_TILE)
            idx = T(f"{b}", size=14, color=DIM).next_to(box, UP, buff=0.08)
            val = T(b_vals[b], size=18, color=FG)
            buckets.add(VGroup(box, val, idx).move_to([-0.65 + b * 0.74, -2.55, 0]))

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

        res_map = VGroup(
            T("0.03 ms", size=24, color=ACCENT, weight=BOLD),
            T("1 step (43× faster than Array)", size=15, color=ACCENT),
        ).arrange(DOWN, aligned_edge=RIGHT, buff=0.05).move_to([6.35, -2.55, 0], aligned_edge=RIGHT)
        res_bst = VGroup(
            T("0.12 ms", size=24, color=FG, weight=BOLD),
            T("3 checks (10× faster than Array)", size=15, color=DIM),
        ).arrange(DOWN, aligned_edge=RIGHT, buff=0.05).move_to([6.35, -0.35, 0], aligned_edge=RIGHT)
        res_arr = VGroup(
            T("1.20 ms", size=24, color=ALERT, weight=BOLD),
            T("8 checks (scans one by one)", size=15, color=DIM),
        ).arrange(DOWN, aligned_edge=RIGHT, buff=0.05).move_to([6.35, 1.55, 0], aligned_edge=RIGHT)

        self.play(
            Create(jump_arrow),
            buckets[4][0].animate.set_fill(ACCENT, opacity=1.0),
            buckets[4][1].animate.set_color(ON_ACCENT),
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
            bst_nodes[104][1].animate.set_color(ON_ACCENT),
            arr_cells[2][0].animate.set_fill(BG_TILE_HI),
            run_time=0.4,
        )
        self.play(FadeIn(res_bst, shift=LEFT * 0.15), run_time=0.25)

        for i in range(3, 8):
            if i == 7:
                self.play(
                    arr_cells[i][0].animate.set_fill(ALERT, opacity=1.0),
                    arr_cells[i][1].animate.set_color(ON_ACCENT),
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
        ).arrange(RIGHT, buff=0.75).move_to([0, 2.42, 0])
        self.play(FadeIn(leg), run_time=0.35)

        def build_linear_chart(cx, title_str, y_max, y_step, data_arr, data_bst, data_map, labels_end):
            ax = Axes(
                x_range=[0.8, 3.2, 1],
                y_range=[0, y_max, y_step],
                x_length=4.75,
                y_length=3.20,
                axis_config={"color": LINE_COL, "stroke_width": 1.8, "include_tip": False, "tick_size": 0.06},
                x_axis_config={"include_ticks": False},
            ).move_to([cx, -0.22, 0])

            ctitle = T(title_str, size=21, color=FG, weight=BOLD).next_to(ax, UP, buff=0.24)
            xlabels = VGroup(
                T("Catalogue Size (log scale)", size=14, color=DIM).next_to(ax.c2p(2, 0), DOWN, buff=0.46),
            )
            for xi, lbl_s in [(1, "100"), (2, "1,000"), (3, "10,000")]:
                pt = ax.c2p(xi, 0)
                xlabels.add(
                    Line(pt + DOWN * 0.06, pt + UP * 0.06, color=LINE_COL, stroke_width=1.8),
                    T(lbl_s, size=15, color=DIM).next_to(pt, DOWN, buff=0.16),
                )
            ylabels = VGroup()
            yv = 0.0
            while yv <= y_max + 1e-6:
                ylabels.add(T(f"{yv:.1f}", size=14, color=DIM).next_to(ax.c2p(0.8, yv), LEFT, buff=0.12))
                yv += y_step

            def mk_series(vals, col):
                pts = [ax.c2p(i + 1, v) for i, v in enumerate(vals)]
                path = VMobject(color=col, stroke_width=3.2).set_points_as_corners(pts)
                dots = VGroup(*[Dot(p, radius=0.062, color=col) for p in pts])
                return path, dots, pts[-1]

            p_a, d_a, e_a = mk_series(data_arr, ALERT)
            p_b, d_b, e_b = mk_series(data_bst, DIM)
            p_m, d_m, e_m = mk_series(data_map, ACCENT)

            l_a = T(labels_end[0], size=17, color=ALERT, weight=BOLD).next_to(e_a, RIGHT, buff=0.12)
            l_b = T(labels_end[1], size=17, color=DIM).next_to(e_b, UP, buff=0.14)
            l_m = T(labels_end[2], size=17, color=ACCENT, weight=BOLD).next_to(e_m, RIGHT, buff=0.12)

            return ax, ctitle, xlabels, ylabels, (p_a, d_a, l_a), (p_b, d_b, l_b), (p_m, d_m, l_m)

        c1 = build_linear_chart(
            -3.35, "1,000 Lookups (ms)", 1.4, 0.4,
            [0.1912, 0.6446, 1.2026], [0.0541, 0.0826, 0.1152], [0.0376, 0.0415, 0.0278],
            ("1.20", "0.12", "0.03"),
        )
        c2 = build_linear_chart(
            3.25, "100 Removals (ms)", 1.8, 0.4,
            [0.0567, 0.2514, 1.6175], [0.0216, 0.0111, 0.0156], [0.0061, 0.0024, 0.0069],
            ("1.62", "0.016", "0.007"),
        )

        self.play(FadeIn(c1[0], c1[1], c1[2], c1[3], c2[0], c2[1], c2[2], c2[3]), run_time=0.55)
        self.play(
            Create(c1[4][0]), Create(c2[4][0]), FadeIn(c1[4][1], c2[4][1], c1[4][2], c2[4][2]),
            Create(c1[5][0]), Create(c2[5][0]), FadeIn(c1[5][1], c2[5][1], c1[5][2], c2[5][2]),
            Create(c1[6][0]), Create(c2[6][0]), FadeIn(c1[6][1], c2[6][1], c1[6][2], c2[6][2]),
            run_time=1.3,
        )

        foot = VGroup(
            T("At 10,000 books: Hash Map finds books 43× faster and removes them 234× faster than Array.", size=18, color=ACCENT),
            T("Array is fastest to append (0.14 ms for 10,000 adds), but lookups and removals dominate desk work.", size=15, color=DIM),
        ).arrange(DOWN, buff=0.08).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(foot), run_time=0.4)
        self.wait(1.6)


# -----------------------------------------------------------------------------
# SLIDE 6: DELIBERATE BREAK TESTS (BST SKEW)
# -----------------------------------------------------------------------------
class Slide06BreakTests(Scene):
    def construct(self):
        h = header("BST Break Test: Sorted Input")
        self.play(FadeIn(h), run_time=0.4)

        divider = Line([0, 1.35, 0], [0, -2.70, 0], color=LINE_COL, stroke_width=1.2)
        labels = VGroup(
            T("Mixed order", size=24, color=ACCENT).move_to([-3.4, 2.15, 0]),
            T("Sorted order", size=24, color=ALERT).move_to([3.4, 2.15, 0]),
        )
        self.play(FadeIn(labels), Create(divider), run_time=0.4)

        mixed = [104, 102, 106, 101, 103, 105, 107]
        ordered = list(range(101, 108))
        input_rows = []
        for cx, values in [(-3.4, mixed), (3.4, ordered)]:
            row = VGroup(*[
                VGroup(tile(0.58, 0.34), T(str(v), size=14)) for v in values
            ]).arrange(RIGHT, buff=0.08).move_to([cx, 1.55, 0])
            input_rows.append(row)
        self.play(FadeIn(*input_rows), run_time=0.4)

        left_positions = {
            104: [-3.4, 0.85, 0],
            102: [-4.7, -0.05, 0], 106: [-2.1, -0.05, 0],
            101: [-5.35, -0.95, 0], 103: [-4.05, -0.95, 0],
            105: [-2.75, -0.95, 0], 107: [-1.45, -0.95, 0],
        }
        parents = {102: 104, 106: 104, 101: 102, 103: 102, 105: 106, 107: 106}
        left_nodes, right_nodes = {}, {}
        left_edges, right_edges = {}, {}
        heights = [
            T("Height: 0", size=20, color=DIM).move_to([-3.4, -1.90, 0]),
            T("Height: 0", size=20, color=DIM).move_to([3.4, -1.90, 0]),
        ]
        self.play(FadeIn(*heights), run_time=0.3)

        for i, value in enumerate(mixed):
            left_node = VGroup(tile(0.68, 0.42), T(str(value), size=18)).move_to(left_positions[value]).set_z_index(2)
            right_value = ordered[i]
            right_pos = [1.25 + i * 0.67, 0.90 - i * 0.39, 0]
            right_node = VGroup(tile(0.64, 0.37), T(str(right_value), size=16)).move_to(right_pos).set_z_index(2)
            left_nodes[value] = left_node
            right_nodes[right_value] = right_node
            animations = [FadeIn(left_node), FadeIn(right_node)]
            if i:
                left_edge = Line(left_positions[parents[value]], left_positions[value], color=LINE_COL, stroke_width=2).set_z_index(0)
                right_edge = Line(right_nodes[ordered[i - 1]].get_center(), right_pos, color=LINE_COL, stroke_width=2).set_z_index(0)
                left_edges[value] = left_edge
                right_edges[right_value] = right_edge
                animations.extend([Create(left_edge), Create(right_edge)])
            left_height = 1 if i == 0 else 2 if i < 3 else 3
            animations.extend([
                input_rows[0][i][0].animate.set_fill(ACCENT),
                input_rows[0][i][1].animate.set_color(ON_ACCENT),
                input_rows[1][i][0].animate.set_fill(ALERT),
                input_rows[1][i][1].animate.set_color(ON_ACCENT),
                Transform(heights[0], T(f"Height: {left_height}", size=20, color=ACCENT).move_to(heights[0])),
                Transform(heights[1], T(f"Height: {i + 1}", size=20, color=ALERT).move_to(heights[1])),
            ])
            self.play(*animations, run_time=0.45)
        self.wait(0.5)

        query = T("Find #107", size=23, color=FG, weight=BOLD).move_to([0, 1.55, 0])
        checks = [
            T("Checks: 0", size=22, color=ACCENT).move_to([-3.4, -2.40, 0]),
            T("Checks: 0", size=22, color=ALERT).move_to([3.4, -2.40, 0]),
        ]
        self.play(FadeOut(*input_rows), FadeIn(query, *checks), run_time=0.4)
        left_path = [104, 106, 107]
        for i in range(7):
            value = ordered[i]
            animations = [
                right_nodes[value][0].animate.set_fill(ALERT),
                right_nodes[value][1].animate.set_color(ON_ACCENT),
                Transform(checks[1], T(f"Checks: {i + 1}", size=22, color=ALERT).move_to(checks[1])),
            ]
            if i:
                animations.append(right_edges[value].animate.set_color(ALERT))
            if i < len(left_path):
                left_value = left_path[i]
                animations.extend([
                    left_nodes[left_value][0].animate.set_fill(ACCENT),
                    left_nodes[left_value][1].animate.set_color(ON_ACCENT),
                    Transform(checks[0], T(f"Checks: {i + 1}", size=22, color=ACCENT).move_to(checks[0])),
                ])
                if i:
                    animations.append(left_edges[left_value].animate.set_color(ACCENT))
            self.play(*animations, run_time=0.40)

        complexity = VGroup(
            T("O(log n) average", size=20, color=ACCENT).move_to([-3.4, -2.92, 0]),
            T("O(n) worst case", size=20, color=ALERT).move_to([3.4, -2.92, 0]),
        )
        measured = T(
            "Measured at 10,000 books: height 30 → 10,000, 179× slower (0.09 ms → 16.60 ms)",
            size=16, color=DIM,
        ).to_edge(DOWN, buff=0.32)
        self.play(FadeIn(complexity, measured), run_time=0.4)
        self.wait(2.0)


# -----------------------------------------------------------------------------
# SLIDE 6b: HASH COLLISIONS
# -----------------------------------------------------------------------------
class Slide06bHashCollisions(Scene):
    def construct(self):
        h = header("Hash Map Break Test: Colliding Keys")
        self.play(FadeIn(h), run_time=0.4)

        formula = T("key % 7", size=26, color=FG).move_to([0, 2.05, 0])
        buckets = VGroup(*[
            VGroup(tile(0.85, 0.38), T(f"[{i}]", size=17, color=DIM)).move_to([-5.4, 1.25 - i * 0.42, 0])
            for i in range(7)
        ])
        chain_count = T("Chain: 0", size=23, color=DIM).move_to([-1.75, -1.95, 0])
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
            self.play(Transform(formula, T(f"{value} % 7 = 0", size=26, color=ALERT).move_to(formula)), run_time=0.28)
            new_node = VGroup(tile(1.05, 0.60, BG_TILE_HI), T(str(value), size=23, color=FG)).move_to([-3.85, 1.95, 0]).set_z_index(2)
            self.play(FadeIn(new_node), run_time=0.18)
            nodes.insert(0, new_node)
            self.play(
                *[node.animate.move_to([-3.85 + i * 1.48, 1.25, 0]) for i, node in enumerate(nodes)],
                buckets[0][0].animate.set_fill(BG_ALERT),
                buckets[0][1].animate.set_color(ALERT),
                Transform(chain_count, T(f"Chain: {len(nodes)}", size=23, color=ALERT).move_to(chain_count)),
                run_time=0.55,
            )
        self.wait(0.5)

        checks = T("Checks: 0", size=23, color=ALERT).move_to([1.75, -1.95, 0])
        self.play(Transform(formula, T("Find #7 (tail of chain)", size=25, color=FG, weight=BOLD).move_to(formula)), FadeIn(checks), run_time=0.4)
        for i, node in enumerate(nodes):
            self.play(
                node[0].animate.set_fill(ACCENT if i == len(nodes) - 1 else ALERT),
                node[1].animate.set_color(ON_ACCENT),
                Transform(checks, T(f"Checks: {i + 1}", size=23, color=ALERT).move_to(checks)),
                run_time=0.42,
            )

        complexity = T("O(1) average  →  O(n) worst case", size=21, color=FG).move_to([0, -2.65, 0])
        measured = T(
            "Measured at 10,000 books (multiples of 20,011): max chain 1 → 10,000, 287× slower (0.03 ms → 8.48 ms)",
            size=16, color=DIM,
        ).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(complexity, measured), run_time=0.4)
        self.wait(2.0)


# -----------------------------------------------------------------------------
# SLIDE 6c: ARRAY CAPACITY & SHIFTING
# -----------------------------------------------------------------------------
class Slide06cArrayCapacity(Scene):
    def construct(self):
        h = header("Array Break Test: Capacity & Shifting")
        self.play(FadeIn(h), run_time=0.4)

        count = T("Stored: 0 / 5", size=25, color=FG).move_to([0, 2.00, 0])
        xs = [-4.4, -2.2, 0, 2.2, 4.4]
        slots = VGroup(*[tile(1.65, 0.96).move_to([x, 0.25, 0]) for x in xs])
        indices = VGroup(*[T(str(i), size=16, color=DIM).move_to([x, -0.52, 0]) for i, x in enumerate(xs)])
        self.play(FadeIn(count, slots, indices), run_time=0.5)

        books = {}
        for i, value in enumerate(range(101, 106)):
            book = VGroup(tile(1.65, 0.96, ACCENT), T(str(value), size=27, color=ON_ACCENT)).move_to([0, 1.40, 0])
            books[value] = book
            self.play(FadeIn(book), run_time=0.18)
            self.play(
                book.animate.move_to([xs[i], 0.25, 0]),
                Transform(count, T(f"Stored: {i + 1} / 5", size=25, color=FG).move_to(count)),
                run_time=0.42,
            )

        pending = VGroup(tile(1.25, 0.82, BG_TILE_HI), T("106", size=24, color=FG)).move_to([0, 1.40, 0])
        result = T("add(106)", size=25, color=FG).move_to([0, -1.28, 0])
        self.play(FadeIn(pending, result), run_time=0.3)
        self.play(pending.animate.move_to([5.95, 0.25, 0]), run_time=0.55)
        rejected = Cross(pending, stroke_color=ALERT, stroke_width=4)
        self.play(Create(rejected), Transform(result, T("add(106) → false (array full)", size=25, color=ALERT).move_to(result)), run_time=0.5)
        self.wait(0.9)

        self.play(
            FadeOut(rejected),
            pending.animate.move_to([0, 1.40, 0]),
            Transform(result, T("remove(102)  →  free slot & shift left", size=24, color=FG).move_to(result)),
            books[102][0].animate.set_fill(ALERT),
            run_time=0.5,
        )
        self.play(FadeOut(books[102]), run_time=0.35)
        self.play(
            *[books[value].animate.set_x(xs[value - 102]) for value in [103, 104, 105]],
            Transform(count, T("Stored: 4 / 5", size=25, color=FG).move_to(count)),
            run_time=0.85,
        )
        self.wait(0.4)
        self.play(pending.animate.move_to([xs[-1], 0.25, 0]), run_time=0.55)
        self.play(
            pending[0].animate.set_fill(ACCENT).stretch_to_fit_width(1.65).stretch_to_fit_height(0.96),
            pending[1].animate.set_color(ON_ACCENT),
            Transform(count, T("Stored: 5 / 5", size=25, color=FG).move_to(count)),
            Transform(result, T("add(106) → true (after O(n) shift)", size=24, color=ACCENT).move_to(result)),
            run_time=0.45,
        )

        # Keep both limitations clearly visible on the held final frame
        pill1_bg = tile(5.6, 0.72, BG_ALERT)
        pill1 = VGroup(pill1_bg, T("1. Full capacity: add() returns false", size=18, color=ALERT, weight=BOLD))
        pill2_bg = tile(5.6, 0.72, BG_TILE)
        pill2 = VGroup(pill2_bg, T("2. Removal: O(n) left-shift to close gap", size=18, color=FG))
        summary = VGroup(pill1, pill2).arrange(RIGHT, buff=0.35).move_to([0, -2.38, 0])
        measured = T(
            "Measured break test (capacity = 100): 100 books added, 101st book rejected (false)",
            size=16, color=DIM,
        ).to_edge(DOWN, buff=0.32)
        self.play(FadeIn(summary, measured), run_time=0.45)
        self.wait(2.0)


# -----------------------------------------------------------------------------
# SLIDE 7: SEARCHING RACE
# -----------------------------------------------------------------------------
class Slide07SearchRace(Scene):
    def construct(self):
        h = header("Linear Search vs Binary Search")
        target_bg = tile(2.55, 0.56, BG_ACCENT)
        target_badge = VGroup(target_bg, T("Target: Book #15", size=18, color=ACCENT, weight=BOLD)).to_edge(UP, buff=0.44).to_edge(RIGHT, buff=0.72)
        self.play(FadeIn(h, target_badge), run_time=0.45)

        n = 16
        cw, gap = 0.66, 0.06
        sx = -((n - 1) * (cw + gap)) / 2

        def build_row(y):
            row = VGroup()
            for i in range(n):
                g = VGroup(tile(cw, 0.58, BG_TILE), T(str(i + 1), size=18, color=FG))
                g.move_to([sx + i * (cw + gap), y, 0])
                row.add(g)
            return row

        l_lin = T("Linear Search (checks one by one)", size=21, color=FG, weight=BOLD).move_to([sx - 0.33, 1.85, 0], aligned_edge=LEFT)
        c_lin = T("Checks: 0", size=21, color=ALERT, weight=BOLD).move_to([-sx + 0.33, 1.85, 0], aligned_edge=RIGHT)
        r_lin = build_row(1.08)

        l_bin = T("Binary Search (halves sorted range)", size=21, color=ACCENT, weight=BOLD).move_to([sx - 0.33, -0.22, 0], aligned_edge=LEFT)
        c_bin = T("Checks: 0", size=21, color=ACCENT, weight=BOLD).move_to([-sx + 0.33, -0.22, 0], aligned_edge=RIGHT)
        r_bin = build_row(-0.98)

        self.play(FadeIn(l_lin, c_lin, r_lin, l_bin, c_bin, r_bin), run_time=0.6)
        self.wait(0.35)

        bin_steps = [(7, range(0, 8)), (11, range(8, 12)), (13, range(12, 14)), (14, [])]
        for step in range(15):
            anims = []
            if step == 14:
                anims += [r_lin[step][0].animate.set_fill(ALERT, opacity=1.0), r_lin[step][1].animate.set_color(ON_ACCENT)]
            else:
                anims.append(r_lin[step][0].animate.set_fill(BG_TILE_HI))
            anims.append(Transform(c_lin, T(f"Checks: {step + 1}", size=21, color=ALERT, weight=BOLD).move_to(c_lin, aligned_edge=RIGHT)))

            if step < len(bin_steps):
                mid, disc = bin_steps[step]
                if mid == 14:
                    anims += [r_bin[mid][0].animate.set_fill(ACCENT, opacity=1.0), r_bin[mid][1].animate.set_color(ON_ACCENT)]
                else:
                    anims.append(r_bin[mid][0].animate.set_fill(ACCENT, opacity=0.35))
                    for d in disc:
                        anims.append(r_bin[d].animate.set_opacity(0.30))
                anims.append(Transform(c_bin, T(f"Checks: {step + 1}", size=21, color=ACCENT, weight=BOLD).move_to(c_bin, aligned_edge=RIGHT)))

            self.play(*anims, run_time=0.42 if step < 4 else 0.14)

        res = VGroup(
            T("With 10,000 books: Linear checks up to", size=21, color=DIM),
            T("10,000", size=23, color=ALERT, weight=BOLD),
            T("while Binary checks at most", size=21, color=DIM),
            T("14", size=23, color=ACCENT, weight=BOLD),
            T("(714× fewer)", size=21, color=FG),
        ).arrange(RIGHT, buff=0.16).move_to([0, -2.42, 0])
        note = T(
            "Prerequisite: Binary Search only works on a sorted list, which is why sorting speed matters next.",
            size=17, color=DIM,
        ).to_edge(DOWN, buff=0.38)
        self.play(FadeIn(res, note, shift=UP * 0.12), run_time=0.5)
        self.wait(1.6)


# -----------------------------------------------------------------------------
# SLIDE 8: SORTING RACE
# -----------------------------------------------------------------------------
class Slide08SortingRace(Scene):
    def construct(self):
        h = header("Sorting Race: Reverse-Ordered Books")
        div = Line(UP * 2.20, DOWN * 2.15, color=LINE_COL, stroke_width=1.2)
        self.play(FadeIn(h, div), run_time=0.45)

        t_ins = T("Insertion Sort  O(n²)", size=25, color=FG, weight=BOLD).move_to([-3.35, 2.00, 0])
        t_mrg = T("Merge Sort  O(n log n)", size=25, color=ACCENT, weight=BOLD).move_to([3.35, 2.00, 0])
        c_ins = T("Comparisons: 0", size=19, color=DIM).move_to([-3.35, 1.50, 0])
        c_mrg = T("Comparisons: 0", size=19, color=DIM).move_to([3.35, 1.50, 0])

        init_vals = [8, 7, 6, 5, 4, 3, 2, 1]
        bw, bgap, by = 0.46, 0.14, -1.80

        def make_bars(cx, col, op=1.0):
            bars = []
            xs = [cx + (i - 3.5) * (bw + bgap) for i in range(8)]
            for i, v in enumerate(init_vals):
                bh = 0.28 * v
                r = tile(bw, bh, col, opacity=op).move_to([xs[i], by + bh / 2, 0])
                num = T(str(v), size=16, color=DIM).next_to(r, DOWN, buff=0.10)
                bars.append(VGroup(r, num))
            return bars, xs

        ins_bars, ins_xs = make_bars(-3.35, ALERT, op=0.85)
        mrg_bars, mrg_xs = make_bars(3.35, ACCENT, op=0.95)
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
                done_m = T("10k books: 0.35 ms, 64.6k checks (105× faster)", size=17, color=ACCENT, weight=BOLD).move_to([3.35, 1.00, 0])
                self.play(FadeIn(done_m), run_time=0.22)

        done_i = T("10k books: 36.54 ms, 49.99M checks", size=17, color=ALERT, weight=BOLD).move_to([-3.35, 1.00, 0])
        self.play(FadeIn(done_i), run_time=0.25)

        twist = T(
            "Twist: on already-sorted books, Insertion Sort wins (0.014 ms vs 0.382 ms) by stopping early in O(n).",
            size=18, color=FG,
        ).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(twist, shift=UP * 0.12), run_time=0.45)
        self.wait(1.6)


# -----------------------------------------------------------------------------
# SLIDE 11: LIVE DEBUGGER DEMO (Alt-Tab Cue for Demo.java)
# -----------------------------------------------------------------------------
class Slide08eLiveDemo(Scene):
    def construct(self):
        h = header("Live Debugger Demo")
        self.play(FadeIn(h), run_time=0.4)

        values = [105, 102, 108, 101, 104]
        xs = [(i - 2.0) * 1.45 for i in range(5)]
        books = {
            value: VGroup(tile(1.15, 0.78), T(str(value), size=26)).move_to([xs[i], 1.45, 0])
            for i, value in enumerate(values)
        }
        self.play(LaggedStart(*[FadeIn(book, shift=UP * 0.15) for book in books.values()], lag_ratio=0.08), run_time=0.75)
        self.play(*[books[value].animate.set_x(xs[i]) for i, value in enumerate(sorted(values))], run_time=0.85)
        self.play(books[104][0].animate.set_fill(ACCENT), books[104][1].animate.set_color(ON_ACCENT), run_time=0.35)

        steps = [
            ("1. Inspect Structures", "Expand array, tree, and 3-bucket map (with collisions)"),
            ("2. Find & Remove", "Find #104, remove #105, watch array shift and root change"),
            ("3. Sort Counts", "Compare insertionCount vs mergeCount on same copy"),
            ("4. Search Counts", "Find #108 and compare linear vs binary comparisons"),
        ]
        cards = VGroup()
        for title_s, body_s in steps:
            bg = tile(6.05, 1.05, BG_TILE)
            t1 = T(title_s, size=20, color=ACCENT, weight=BOLD).move_to(bg.get_left() + RIGHT * 0.28 + UP * 0.22, aligned_edge=LEFT)
            t2 = T(body_s, size=14, color=FG).move_to(bg.get_left() + RIGHT * 0.28 + DOWN * 0.22, aligned_edge=LEFT)
            cards.add(VGroup(bg, t1, t2))

        grid = VGroup(
            VGroup(cards[0], cards[1]).arrange(RIGHT, buff=0.30),
            VGroup(cards[2], cards[3]).arrange(RIGHT, buff=0.30),
        ).arrange(DOWN, buff=0.28).move_to([0, -1.05, 0])

        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.14) for c in cards], lag_ratio=0.12), run_time=0.8)

        bp = T(
            "Breakpoints: array.find(104), Sorting.insertionSort, Searching.linearSearch",
            size=16, color=DIM,
        ).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(bp), run_time=0.4)
        self.wait(2.0)


# -----------------------------------------------------------------------------
# SLIDE 12: RECOMMENDATION
# -----------------------------------------------------------------------------
class Slide09Recommendation(Scene):
    def construct(self):
        h = header("Our Recommendation for Riverside Library")
        self.play(FadeIn(h), run_time=0.4)

        card_y = 0.72
        card_w, card_h = 4.05, 3.60
        card_xs = [-4.35, 0.0, 4.35]

        def make_card_shell(cx, role_str, title_str):
            bg = tile(card_w, card_h, BG_TILE).move_to([cx, card_y, 0])
            role = T(role_str, size=13, color=DIM, weight=BOLD).move_to([cx, card_y + 1.46, 0])
            title = T(title_str, size=29, color=ACCENT, weight=BOLD).move_to([cx, card_y + 1.00, 0])
            sep = Line(
                [cx - 1.68, card_y - 0.90, 0],
                [cx + 1.68, card_y - 0.90, 0],
                color=LINE_COL, stroke_width=1.0,
            )
            return bg, VGroup(bg, role, title, sep)

        def make_stat_pair(cx, left_big, left_sub, right_big, right_sub, left_size=24, right_size=24):
            s1 = VGroup(
                T(left_big, size=left_size, color=FG, weight=BOLD),
                T(left_sub, size=13, color=DIM),
            ).arrange(DOWN, buff=0.06).move_to([cx - 0.95, card_y - 1.36, 0])
            mid_sep = Line(
                [cx, card_y - 1.08, 0],
                [cx, card_y - 1.62, 0],
                color=LINE_COL, stroke_width=1.0,
            )
            s2 = VGroup(
                T(right_big, size=right_size, color=ACCENT, weight=BOLD),
                T(right_sub, size=13, color=DIM),
            ).arrange(DOWN, buff=0.06).move_to([cx + 0.95, card_y - 1.36, 0])
            return VGroup(s1, mid_sep, s2)

        # ---- Card 1: Hash Map ----
        _, c1_shell = make_card_shell(card_xs[0], "DATA STRUCTURE", "Hash Map")
        gfx_y = card_y - 0.06

        # Mini key + buckets for O(1) direct jump
        h_key = VGroup(
            tile(0.92, 0.48, BG_ACCENT),
            T("#104", size=17, color=ACCENT, weight=BOLD),
        ).move_to([card_xs[0] - 1.16, gfx_y + 0.30, 0])

        h_buckets = VGroup()
        b_labels = ["0", "1", "2", "3", "4"]
        b_start_x = card_xs[0] - 1.12
        for i, bl in enumerate(b_labels):
            bx = b_start_x + i * 0.56
            box = tile(0.48, 0.44, BG_TILE_HI)
            idx_t = T(bl, size=11, color=DIM).next_to(box, DOWN, buff=0.06)
            val_t = T("104" if i == 4 else "", size=13, color=ON_ACCENT, weight=BOLD).move_to(box)
            if i == 4:
                val_t.set_opacity(0)
            h_buckets.add(VGroup(box, idx_t, val_t).move_to([bx, gfx_y - 0.36, 0]))

        h_jump = CurvedArrow(
            h_key.get_right() + RIGHT * 0.06,
            h_buckets[4][0].get_top() + UP * 0.06,
            angle=-0.42, color=ACCENT, stroke_width=2.6, tip_length=0.15,
        )
        h_fn_lbl = T("h(k) → O(1)", size=14, color=ACCENT).move_to([card_xs[0] + 0.44, gfx_y + 0.44, 0])
        c1_stats = make_stat_pair(card_xs[0], "43×", "faster lookup", "234×", "faster remove")

        # ---- Card 2: Binary Search ----
        _, c2_shell = make_card_shell(card_xs[1], "SEARCH", "Binary Search")

        bs_cells = VGroup()
        bs_vals = ["1", "2", "3", "4", "5", "6", "7", "8"]
        for i, bv in enumerate(bs_vals):
            cell_bg = tile(0.38, 0.46, BAR_LOW)
            cell_t = T(bv, size=14, color=FG)
            bs_cells.add(VGroup(cell_bg, cell_t))
        bs_cells.arrange(RIGHT, buff=0.06).move_to([card_xs[1], gfx_y + 0.14, 0])

        bs_bracket_1 = Line(
            bs_cells[0].get_bottom() + DOWN * 0.18,
            bs_cells[7].get_bottom() + DOWN * 0.18,
            color=DIM, stroke_width=2.0,
        )
        bs_bracket_2 = Line(
            bs_cells[4].get_bottom() + DOWN * 0.18,
            bs_cells[7].get_bottom() + DOWN * 0.18,
            color=ACCENT, stroke_width=2.4,
        )
        bs_bracket_3 = Line(
            bs_cells[4].get_bottom() + DOWN * 0.18,
            bs_cells[5].get_bottom() + DOWN * 0.18,
            color=ACCENT, stroke_width=2.6,
        )
        bs_bracket_4 = Line(
            bs_cells[5].get_left() + DOWN * 0.41,
            bs_cells[5].get_right() + DOWN * 0.41,
            color=ACCENT, stroke_width=3.0,
        )
        bs_step_lbl = T("Halves each step", size=13, color=DIM).move_to([card_xs[1], gfx_y - 0.48, 0])
        c2_stats = make_stat_pair(card_xs[1], "14", "max checks / 10k", "714×", "vs Linear")

        # ---- Card 3: Merge Sort ----
        _, c3_shell = make_card_shell(card_xs[2], "SORT", "Merge Sort")

        ms_init = [6, 5, 4, 3, 2, 1]
        ms_bw, ms_gap = 0.36, 0.10
        ms_base_y = gfx_y - 0.42
        ms_xs = [card_xs[2] + (i - 2.5) * (ms_bw + ms_gap) for i in range(6)]
        ms_bars = {}
        ms_bar_grp = VGroup()
        for i, v in enumerate(ms_init):
            bh = 0.165 * v
            r = tile(ms_bw, bh, ALERT, opacity=0.88).move_to([ms_xs[i], ms_base_y + bh / 2, 0])
            ms_bars[v] = r
            ms_bar_grp.add(r)
        ms_lbl = T("Reverse input", size=13, color=DIM).move_to([card_xs[2], gfx_y - 0.66, 0])
        c3_stats = make_stat_pair(card_xs[2], "105×", "vs Insertion", "O(n log n)", "always", left_size=24, right_size=19)

        # Reveal card shells + initial visuals
        self.play(
            LaggedStart(
                FadeIn(c1_shell, h_key, h_buckets, shift=UP * 0.18),
                FadeIn(c2_shell, bs_cells, bs_bracket_1, bs_step_lbl, shift=UP * 0.18),
                FadeIn(c3_shell, ms_bar_grp, ms_lbl, shift=UP * 0.18),
                lag_ratio=0.14,
            ),
            run_time=0.80,
        )

        # Animate Card 1: Hash Map O(1) jump
        self.play(
            Create(h_jump),
            FadeIn(h_fn_lbl, shift=UP * 0.08),
            run_time=0.45,
        )
        self.play(
            h_buckets[4][0].animate.set_fill(ACCENT, opacity=1.0),
            h_buckets[4][2].animate.set_opacity(1.0),
            FadeIn(c1_stats, shift=UP * 0.10),
            run_time=0.40,
        )

        # Animate Card 2: Binary Search halving
        self.play(
            *[bs_cells[i].animate.set_opacity(0.20) for i in range(0, 4)],
            Transform(bs_bracket_1, bs_bracket_2),
            run_time=0.38,
        )
        self.play(
            *[bs_cells[i].animate.set_opacity(0.20) for i in range(6, 8)],
            Transform(bs_bracket_1, bs_bracket_3),
            run_time=0.35,
        )
        self.play(
            bs_cells[4].animate.set_opacity(0.20),
            bs_cells[5][0].animate.set_fill(ACCENT, opacity=1.0),
            bs_cells[5][1].animate.set_color(ON_ACCENT),
            Transform(bs_bracket_1, bs_bracket_4),
            FadeIn(c2_stats, shift=UP * 0.10),
            run_time=0.38,
        )

        # Animate Card 3: Merge Sort 2-pass visual sort from reverse order
        pass1 = [5, 6, 3, 4, 1, 2]
        self.play(
            *[ms_bars[v].animate.set_x(ms_xs[i]).set_fill(BAR_SORT, opacity=0.95) for i, v in enumerate(pass1)],
            run_time=0.42,
        )
        pass2 = [1, 2, 3, 4, 5, 6]
        self.play(
            *[ms_bars[v].animate.set_x(ms_xs[i]).set_fill(ACCENT, opacity=1.0) for i, v in enumerate(pass2)],
            Transform(ms_lbl, T("Predictable every run", size=13, color=ACCENT).move_to(ms_lbl)),
            FadeIn(c3_stats, shift=UP * 0.10),
            run_time=0.48,
        )

        # ---- Bottom Section: Visual "When to Switch" Upgrade Flow ----
        rule = Line(LEFT * 6.37, RIGHT * 6.37, color=LINE_COL, stroke_width=1.2).move_to([0, -1.36, 0])
        bot_y = -2.52
        bot_h = 1.78

        # Left card: Triggers (Range queries + Multi-branch)
        trig_w = 5.50
        trig_cx = -3.62
        trig_bg = tile(trig_w, bot_h, BG_TILE).move_to([trig_cx, bot_y, 0])
        trig_hdr = T("WHEN TO SWITCH", size=13, color=ALERT, weight=BOLD).move_to(
            [trig_bg.get_left()[0] + 0.30, bot_y + 0.62, 0], aligned_edge=LEFT
        )

        # Trigger 1 graphic: Range query [#2000..#3000]
        rg_cx = trig_cx - 1.25
        rg_slots = VGroup(*[tile(0.28, 0.30, BAR_LOW) for _ in range(6)]).arrange(RIGHT, buff=0.05)
        rg_slots.move_to([rg_cx, bot_y + 0.08, 0])
        rg_span = Line(
            rg_slots[2].get_bottom() + DOWN * 0.09,
            rg_slots[4].get_bottom() + DOWN * 0.09,
            color=ALERT, stroke_width=2.6,
        )
        rg_sub = VGroup(
            T("Range Queries", size=15, color=FG, weight=BOLD),
            T("#2000 to #3000", size=12, color=DIM),
        ).arrange(DOWN, buff=0.04).move_to([rg_cx, bot_y - 0.48, 0])

        # Vertical mini separator between the two triggers
        trig_mid = Line(
            [trig_cx + 0.12, bot_y + 0.36, 0],
            [trig_cx + 0.12, bot_y - 0.64, 0],
            color=LINE_COL, stroke_width=1.0,
        )

        # Trigger 2 graphic: Multi-branch network
        br_cx = trig_cx + 1.42
        br_top = [br_cx, bot_y + 0.28, 0]
        br_l = [br_cx - 0.56, bot_y - 0.08, 0]
        br_r = [br_cx + 0.56, bot_y - 0.08, 0]
        br_lines = VGroup(
            Line(br_top, br_l, color=LINE_COL, stroke_width=2.0),
            Line(br_top, br_r, color=LINE_COL, stroke_width=2.0),
            Line(br_l, br_r, color=LINE_COL, stroke_width=1.6),
        ).set_z_index(1)
        br_nodes = VGroup(
            Dot(br_top, radius=0.09, color=FG),
            Dot(br_l, radius=0.09, color=DIM),
            Dot(br_r, radius=0.09, color=DIM),
        ).set_z_index(2)
        br_sub = VGroup(
            T("Multi-Branch", size=15, color=FG, weight=BOLD),
            T("Shared catalogue", size=12, color=DIM),
        ).arrange(DOWN, buff=0.04).move_to([br_cx, bot_y - 0.48, 0])

        trig_card = VGroup(trig_bg, trig_hdr, rg_slots, rg_sub, trig_mid, br_lines, br_nodes, br_sub)

        # Center switch arrow
        sw_arrow = Arrow(
            [trig_bg.get_right()[0] + 0.14, bot_y, 0],
            [0.34, bot_y, 0],
            buff=0, color=ALERT, stroke_width=2.8, max_tip_length_to_length_ratio=0.22,
        )
        sw_lbl = T("from Hash Map", size=12, color=DIM).next_to(sw_arrow, UP, buff=0.10)

        # Right card: Upgrade target (Balanced Tree / B-Tree)
        up_w = 5.90
        up_cx = 3.42
        up_bg = tile(up_w, bot_h, BG_TILE).move_to([up_cx, bot_y, 0])
        up_text = VGroup(
            T("UPGRADE TO", size=13, color=DIM, weight=BOLD),
            T("Balanced Tree", size=22, color=ACCENT, weight=BOLD),
            T("or B-Tree DB", size=22, color=ACCENT, weight=BOLD),
            T("Ordered & disk-backed", size=13, color=DIM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.09).move_to(
            [up_bg.get_left()[0] + 0.34, bot_y, 0], aligned_edge=LEFT
        )

        # B-Tree mini diagram on right half of upgrade card
        bt_cx = up_cx + 1.38
        bt_root_pos = [bt_cx, bot_y + 0.36, 0]
        bt_root = VGroup(
            tile(1.44, 0.38, BG_TILE_HI),
            T("2000  |  3000", size=13, color=FG, weight=BOLD),
        ).move_to(bt_root_pos).set_z_index(2)

        bt_leaf_xs = [bt_cx - 1.00, bt_cx, bt_cx + 1.00]
        bt_leaf_y = bot_y - 0.38
        bt_leaf_lbls = ["< 2000", "2k..3k", "> 3000"]
        bt_edges = VGroup()
        bt_leaves = VGroup()
        for lx, ll in zip(bt_leaf_xs, bt_leaf_lbls):
            e = Line(bt_root_pos, [lx, bt_leaf_y, 0], color=LINE_COL, stroke_width=2.0).set_z_index(1)
            bt_edges.add(e)
            lf = VGroup(
                tile(0.84, 0.38, BG_TILE_HI),
                T(ll, size=12, color=DIM, weight=BOLD),
            ).move_to([lx, bt_leaf_y, 0]).set_z_index(2)
            bt_leaves.add(lf)

        up_card_base = VGroup(up_bg, up_text, bt_root)

        self.play(Create(rule), FadeIn(trig_card, shift=UP * 0.14), run_time=0.50)
        self.play(
            *[rg_slots[i].animate.set_fill(ALERT, opacity=0.95) for i in (2, 3, 4)],
            Create(rg_span),
            *[n.animate.set_color(ALERT) for n in br_nodes],
            run_time=0.45,
        )
        self.play(
            GrowArrow(sw_arrow),
            FadeIn(sw_lbl),
            FadeIn(up_card_base, shift=LEFT * 0.16),
            run_time=0.50,
        )
        self.play(
            LaggedStart(*[Create(e) for e in bt_edges], lag_ratio=0.10),
            LaggedStart(*[FadeIn(lf, shift=UP * 0.10) for lf in bt_leaves], lag_ratio=0.10),
            run_time=0.48,
        )
        self.play(
            bt_edges[1].animate.set_color(ACCENT).set_stroke(width=2.8),
            bt_leaves[1][0].animate.set_fill(ACCENT, opacity=1.0),
            bt_leaves[1][1].animate.set_color(ON_ACCENT),
            run_time=0.38,
        )
        self.wait(1.8)


# -----------------------------------------------------------------------------
# SLIDE 13: WHAT WE LEARNED & Q&A
# -----------------------------------------------------------------------------
class Slide10LearnedQA(Scene):
    def construct(self):
        h = header("What We Learned")
        self.play(FadeIn(h), run_time=0.4)

        card_y = 0.78
        card_w, card_h = 4.05, 3.55
        card_xs = [-4.35, 0.0, 4.35]

        def make_card_shell(cx, role_str, title_str):
            bg = tile(card_w, card_h, BG_TILE).move_to([cx, card_y, 0])
            role = T(role_str, size=13, color=DIM, weight=BOLD).move_to([cx, card_y + 1.44, 0])
            title = T(title_str, size=27, color=ACCENT, weight=BOLD).move_to([cx, card_y + 0.98, 0])
            sep = Line(
                [cx - 1.68, card_y - 0.88, 0],
                [cx + 1.68, card_y - 0.88, 0],
                color=LINE_COL, stroke_width=1.0,
            )
            return VGroup(bg, role, title, sep)

        def make_stat_pair(cx, left_big, left_sub, right_big, right_sub):
            s1 = VGroup(
                T(left_big, size=23, color=FG, weight=BOLD),
                T(left_sub, size=13, color=DIM),
            ).arrange(DOWN, buff=0.06).move_to([cx - 0.95, card_y - 1.34, 0])
            mid_sep = Line(
                [cx, card_y - 1.06, 0],
                [cx, card_y - 1.60, 0],
                color=LINE_COL, stroke_width=1.0,
            )
            s2 = VGroup(
                T(right_big, size=23, color=ACCENT, weight=BOLD),
                T(right_sub, size=13, color=DIM),
            ).arrange(DOWN, buff=0.06).move_to([cx + 0.95, card_y - 1.34, 0])
            return VGroup(s1, mid_sep, s2)

        gfx_y = card_y - 0.04

        # ---- Card 1: Surprise (Insertion Sort beats Merge Sort on sorted input) ----
        c1_shell = make_card_shell(card_xs[0], "SURPRISE", "Insertion Wins")
        c1_sub = T("On sorted books (10k)", size=13, color=DIM).move_to([card_xs[0], gfx_y + 0.50, 0])

        bar_left_x = card_xs[0] - 0.76
        ins_y = gfx_y + 0.08
        mrg_y = gfx_y - 0.40

        ins_lbl = T("Insertion", size=14, color=ACCENT, weight=BOLD).move_to([bar_left_x - 0.12, ins_y, 0], aligned_edge=RIGHT)
        mrg_lbl = T("Merge", size=14, color=DIM).move_to([bar_left_x - 0.12, mrg_y, 0], aligned_edge=RIGHT)

        ins_bar = tile(0.20, 0.28, ACCENT).move_to([bar_left_x + 0.10, ins_y, 0])
        mrg_bar = tile(1.52, 0.28, ALERT, opacity=0.88).move_to([bar_left_x + 0.76, mrg_y, 0])

        ins_val = T("0.014 ms", size=14, color=ACCENT, weight=BOLD).next_to(ins_bar, RIGHT, buff=0.14)
        mrg_val = T("0.382 ms", size=14, color=DIM).next_to(mrg_bar, RIGHT, buff=0.12)

        c1_stats = make_stat_pair(card_xs[0], "27×", "faster sorted", "O(n)", "early stop")

        # ---- Card 2: Bug Fixed (Recursive BST StackOverflow -> Iterative loop) ----
        c2_shell = make_card_shell(card_xs[1], "BUG FIXED", "Iterative BST")

        st_cx = card_xs[1] - 1.05
        st_base_y = gfx_y - 0.58
        st_frames = VGroup()
        for i in range(5):
            f_bg = tile(1.06, 0.15, BAR_MID)
            f_bg.move_to([st_cx, st_base_y + i * 0.19, 0])
            st_frames.add(f_bg)

        st_limit_y = st_base_y + 3 * 0.19 + 0.095
        st_limit = DashedLine(
            [st_cx - 0.68, st_limit_y, 0],
            [st_cx + 0.68, st_limit_y, 0],
            color=ALERT, stroke_width=1.8, dash_length=0.10,
        )
        st_lbl = T("Recursion", size=13, color=DIM).move_to([st_cx, gfx_y + 0.56, 0])

        fix_arrow = Arrow(
            [card_xs[1] - 0.28, gfx_y - 0.08, 0],
            [card_xs[1] + 0.34, gfx_y - 0.08, 0],
            buff=0, color=ACCENT, stroke_width=2.4, max_tip_length_to_length_ratio=0.30,
        )

        lp_cx = card_xs[1] + 1.06
        lp_lbl = T("Loop", size=13, color=ACCENT, weight=BOLD).move_to([lp_cx, gfx_y + 0.56, 0])
        lp_box = VGroup(
            tile(1.12, 0.44, BG_ACCENT),
            T("while", size=16, color=ACCENT, weight=BOLD),
        ).move_to([lp_cx, gfx_y - 0.08, 0])
        lp_arc = CurvedArrow(
            lp_box.get_top() + RIGHT * 0.28 + UP * 0.06,
            lp_box.get_top() + LEFT * 0.28 + UP * 0.06,
            angle=1.35, color=ACCENT, stroke_width=2.2, tip_length=0.13,
        )
        lp_sub = T("1 frame", size=12, color=DIM).next_to(lp_box, DOWN, buff=0.14)

        c2_stats = make_stat_pair(card_xs[1], "10,000", "sorted depth", "O(1)", "stack space")

        # ---- Card 3: Next Step (Dynamic Rehashing: 4 buckets -> 8 buckets) ----
        c3_shell = make_card_shell(card_xs[2], "NEXT STEP", "Dynamic Rehash")

        rh_lbl = T("Load > 0.75", size=13, color=DIM).move_to([card_xs[2], gfx_y + 0.54, 0])

        # Initial 4 buckets (packed)
        b4 = VGroup()
        for i in range(4):
            box = tile(0.56, 0.42, BAR_LOW)
            dot = Dot(ORIGIN, radius=0.075, color=FG)
            if i == 3:
                dot.set_opacity(0)
            b4.add(VGroup(box, dot))
        b4.arrange(RIGHT, buff=0.10).move_to([card_xs[2], gfx_y - 0.08, 0])

        # Target 8 buckets (expanded & spread)
        b8 = VGroup()
        filled_8 = {0, 2, 5, 7}
        for i in range(8):
            is_filled = i in filled_8
            box = tile(0.34, 0.42, BG_ACCENT if is_filled else BG_TILE_HI)
            dot = Dot(ORIGIN, radius=0.065, color=ACCENT if is_filled else BG_TILE)
            if not is_filled:
                dot.set_opacity(0)
            b8.add(VGroup(box, dot))
        b8.arrange(RIGHT, buff=0.07).move_to([card_xs[2], gfx_y - 0.08, 0])

        rh_sub = T("4 buckets", size=13, color=DIM).move_to([card_xs[2], gfx_y - 0.56, 0])
        c3_stats = make_stat_pair(card_xs[2], "> 0.75", "load trigger", "2×", "bucket resize")

        # Reveal card shells + starting visuals
        self.play(
            LaggedStart(
                FadeIn(c1_shell, c1_sub, ins_lbl, mrg_lbl, shift=UP * 0.18),
                FadeIn(c2_shell, st_lbl, st_limit, shift=UP * 0.18),
                FadeIn(c3_shell, rh_lbl, b4, rh_sub, shift=UP * 0.18),
                lag_ratio=0.14,
            ),
            run_time=0.80,
        )

        # Animate Card 1: Sorted speed race
        self.play(
            GrowFromEdge(ins_bar, LEFT),
            GrowFromEdge(mrg_bar, LEFT),
            run_time=0.55,
        )
        self.play(
            FadeIn(ins_val, mrg_val, shift=RIGHT * 0.08),
            FadeIn(c1_stats, shift=UP * 0.10),
            run_time=0.38,
        )

        # Animate Card 2: Recursive stack piles up & overflows -> switches to iterative loop
        self.play(
            LaggedStart(
                *[FadeIn(f, shift=UP * 0.10) for f in st_frames],
                lag_ratio=0.14,
            ),
            run_time=0.55,
        )
        self.play(
            st_frames[3].animate.set_fill(ALERT, opacity=0.95),
            st_frames[4].animate.set_fill(ALERT, opacity=1.0),
            Transform(st_lbl, T("StackOverflow!", size=13, color=ALERT, weight=BOLD).move_to(st_lbl)),
            run_time=0.32,
        )
        self.play(
            GrowArrow(fix_arrow),
            FadeIn(lp_lbl, lp_box, lp_sub, shift=LEFT * 0.12),
            run_time=0.45,
        )
        self.play(
            Create(lp_arc),
            FadeIn(c2_stats, shift=UP * 0.10),
            run_time=0.40,
        )

        # Animate Card 3: Bucket hits > 0.75 load -> flashes coral -> rehashes to 8 cyan buckets
        self.play(
            b4[3][1].animate.set_opacity(1.0).set_color(ALERT),
            *[b4[i][0].animate.set_fill(BG_ALERT) for i in range(4)],
            *[b4[i][1].animate.set_color(ALERT) for i in range(3)],
            Transform(rh_lbl, T("Load = 1.00  (resize!)", size=13, color=ALERT, weight=BOLD).move_to(rh_lbl)),
            run_time=0.45,
        )
        self.play(
            ReplacementTransform(b4, b8),
            Transform(rh_lbl, T("Load = 0.50", size=13, color=ACCENT, weight=BOLD).move_to(rh_lbl)),
            Transform(rh_sub, T("8 buckets (2×)", size=13, color=ACCENT).move_to(rh_sub)),
            FadeIn(c3_stats, shift=UP * 0.10),
            run_time=0.55,
        )

        # ---- Closing Q&A Footer ----
        rule = Line(LEFT * 3.0, RIGHT * 3.0, color=LINE_COL, stroke_width=1.4).move_to([0, -1.42, 0])
        qa1 = T("Thank You", size=38, color=FG, weight=BOLD)
        qa2 = T("Any Questions?", size=26, color=ACCENT)
        qa = VGroup(qa1, qa2).arrange(DOWN, buff=0.14).move_to([0, -2.42, 0])
        self.play(Create(rule), FadeIn(qa, shift=UP * 0.15), run_time=0.55)
        self.wait(2.0)
