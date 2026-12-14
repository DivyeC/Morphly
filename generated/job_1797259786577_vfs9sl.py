from manim import *

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0

class Main(Scene):
    def construct(self):
        # 1. Title
        title = Text("Pythagorean Theorem", font_size=48, color=BLUE).to_edge(UP, buff=0.5)
        self.play(Write(title))
        self.wait(0.5)

        # 2. Right Triangle Setup
        a_val, b_val = 3, 4
        triangle = Polygon(
            ORIGIN, a_val * RIGHT, a_val * RIGHT + b_val * UP,
            color=WHITE, stroke_width=6
        ).move_to(ORIGIN).shift(0.5 * DOWN)

        # Labels for sides
        label_a = MathTex("a", font_size=40).next_to(triangle.get_bottom(), DOWN, buff=0.2)
        label_b = MathTex("b", font_size=40).next_to(triangle.get_right(), RIGHT, buff=0.2)
        label_c = MathTex("c", font_size=40).move_to(triangle.get_center() + 0.6 * UP + 0.3 * LEFT)

        # Right angle mark
        angle_mark = Angle(
            Line(ORIGIN, a_val * RIGHT),
            Line(ORIGIN, b_val * UP),
            radius=0.4, color=YELLOW
        ).shift(triangle.get_vertices()[0])

        self.play(Create(triangle), Create(angle_mark))
        self.play(Write(label_a), Write(label_b), Write(label_c))
        self.wait(1)

        # 3. Formula
        formula = MathTex("a^2 + b^2 = c^2", font_size=50, color=YELLOW).next_to(title, DOWN, buff=0.5)
        self.play(Write(formula))
        self.wait(1)

        # 4. Visual Proof: Squares on sides
        # Square on side a (bottom)
        sq_a = Square(side_length=a_val, color=BLUE, fill_opacity=0.3).next_to(triangle, DOWN, buff=0)
        txt_a2 = MathTex("a^2", font_size=36, color=BLUE).move_to(sq_a.get_center())

        # Square on side b (right)
        sq_b = Square(side_length=b_val, color=GREEN, fill_opacity=0.3).next_to(triangle, RIGHT, buff=0)
        txt_b2 = MathTex("b^2", font_size=36, color=GREEN).move_to(sq_b.get_center())

        # Square on side c (hypotenuse) - rotated
        c_len = np.sqrt(a_val**2 + b_val**2)
        angle_c = np.arctan2(b_val, a_val)
        sq_c = Square(side_length=c_len, color=RED, fill_opacity=0.3)
        sq_c.rotate(angle_c)
        # Position sq_c so one side aligns with hypotenuse
        hyp_start = triangle.get_vertices()[0]
        hyp_end = triangle.get_vertices()[2]
        sq_c.move_to((hyp_start + hyp_end) / 2)
        # Shift outward along normal
        normal = np.array([-b_val, a_val, 0]) / c_len
        sq_c.shift(normal * c_len / 2)
        txt_c2 = MathTex("c^2", font_size=36, color=RED).move_to(sq_c.get_center())

        squares = VGroup(sq_a, sq_b, sq_c)
        labels_sq = VGroup(txt_a2, txt_b2, txt_c2)

        self.play(
            FadeIn(sq_a), Write(txt_a2),
            FadeIn(sq_b), Write(txt_b2),
            FadeIn(sq_c), Write(txt_c2),
            run_time=2
        )
        self.wait(1)

        # 5. Numeric Example
        nums = MathTex("3^2 + 4^2 = 5^2", font_size=48, color=GOLD).to_edge(DOWN, buff=1.0)
        calc = MathTex("9 + 16 = 25", font_size=48, color=GOLD).next_to(nums, UP, buff=0.3)
        self.play(Write(nums), Write(calc))
        self.wait(2)

        # 6. Final Summary
        summary = Text("In any right triangle:\narea of square on hypotenuse\n= sum of areas on other two sides",
                       font_size=32, line_spacing=1.2).to_edge(DOWN, buff=1.5)
        self.play(FadeOut(nums), FadeOut(calc), Write(summary))
        self.wait(2)