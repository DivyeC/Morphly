from manim import *

class Main(Scene):
    def construct(self):
        # Title
        title = Text("Riemann Zeta Critical Strip", font_size=36)
        title.to_edge(UP)
        self.play(Write(title))

        # Axes: Re(s) horizontal, Im(s) vertical
        axes = Axes(
            x_range=[0, 1, 0.2],
            y_range=[-15, 15, 5],
            x_length=8,
            y_length=6,
            axis_config={"color": GREY},
            tips=False,
        )
        axes.move_to(DOWN * 0.8)
        self.play(Create(axes))

        # Labels
        re_label = MathTex("Re(s)", font_size=30).next_to(axes.x_axis, RIGHT)
        im_label = MathTex("Im(s)", font_size=30).next_to(axes.y_axis, UP)
        self.play(Write(re_label), Write(im_label))

        # Critical line Re(s) = 1/2
        critical_line = axes.plot(lambda t: 0.5, t_range=[-15, 15], color=TEAL)
        critical_label = MathTex("Re(s) = \\frac{1}{2}", font_size=30).next_to(critical_line, RIGHT)
        self.play(Create(critical_line), Write(critical_label))

        # Non-trivial zeros on the critical line (first few known zeros Im(s) ≈ ±14.13, ±21.02, ±25.01, ±30.42)
        zeros_data = [
            (14.13, "z_1"),
            (21.02, "z_2"),
            (25.01, "z_3"),
            (30.42, "z_4"),
        ]

        spirals = VGroup()
        zero_marks = VGroup()

        for im_val, name in zeros_data:
            # Point on critical line
            point = axes.c2p(0.5, im_val)
            # Spiral vector: rotating line from origin to point, glowing effect
            spiral = always_redraw(
                lambda t, p=point: Line(
                    axes.c2p(0, 0),
                    p,
                    color=YELLOW,
                    stroke_width=4,
                    stroke_opacity=0.8,
                ).rotate(t * 0.5)  # slow rotation
            )
            # Mark the zero
            mark = Dot(point, color=GOLD, radius=0.15)
            label = MathTex(f"{{{name}}}", font_size=24).next_to(mark, RIGHT)
            spirals.add(spiral)
            zero_marks.add(mark, label)

        # Animate spirals growing and marking zeros
        self.play(
            *[Create(spiral) for spiral in spirals],
            LaggedStartMap(FadeIn, zero_marks, shift=UP),
            run_time=3,
        )
        self.wait(1)