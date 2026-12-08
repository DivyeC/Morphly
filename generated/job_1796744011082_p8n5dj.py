from manim import *

class Main(Scene):
    def construct(self):
        title = Text("Drawing a Kite", font_size=36)
        title.to_edge(UP)
        self.play(Write(title))

        # Kite frame
        spine = Line(UP * 2, DOWN * 2, color=WHITE)
        cross = Line(LEFT * 1.5, RIGHT * 1.5, color=WHITE)
        cross.move_to(UP * 0.5)

        # Kite sail
        top = UP * 2
        left = LEFT * 1.5 + UP * 0.5
        bottom = DOWN * 2
        right = RIGHT * 1.5 + UP * 0.5
        sail = Polygon(top, left, bottom, right, color=YELLOW, fill_opacity=0.6)

        # Tail
        tail_start = DOWN * 2
        tail_end = DOWN * 3.5 + LEFT * 0.5
        tail = Line(tail_start, tail_end, color=RED)

        # Bow on tail
        bow = Circle(radius=0.1, color=RED, fill_opacity=1)
        bow.move_to(tail_end)

        self.play(Create(spine), Create(cross))
        self.play(Create(sail))
        self.play(Create(tail), FadeIn(bow))

        self.wait(1)