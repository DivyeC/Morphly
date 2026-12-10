from manim import *

class Main(Scene):
    def construct(self):
        # Coordinate plane
        axes = Axes(
            x_range=[-1.5, 1.5, 1],
            y_range=[-1.5, 1.5, 1],
            axis_config={"color": GREY},
            tips=False,
        )
        self.add(axes)

        # Unit circle
        circle = Circle(radius=1, color=BLUE, fill_opacity=0.1)
        circle.move_to(ORIGIN)

        # Rotating radius line
        radius_line = Line(ORIGIN, RIGHT, color=YELLOW, stroke_width=4)
        angle_arc = Arc(radius=0.5, start_angle=0, angle=0, color=YELLOW, stroke_width=2)

        # Sine and Cosine labels and projection lines
        cos_label = MathTex(r"\cos(\theta)", font_size=36).next_to(axes.c2p(1, 0), UP, buff=0.2)
        sin_label = MathTex(r"\sin(\theta)", font_size=36).next_to(axes.c2p(0, 1), RIGHT, buff=0.2)

        cos_line = DashedLine(start=ORIGIN, end=axes.c2p(1, 0), color=YELLOW, stroke_width=2)
        sin_line = DashedLine(start=ORIGIN, end=axes.c2p(0, 1), color=YELLOW, stroke_width=2)

        self.play(Create(circle), Create(axes))
        self.play(Create(radius_line), Create(angle_arc))
        self.play(Write(cos_label), Write(sin_label))
        self.play(Create(cos_line), Create(sin_line))

        # Animate rotation with dynamic projections
        theta = ValueTracker(0)

        def get_projections(alpha):
            theta.set_value(alpha)
            angle = alpha
            x = np.cos(angle)
            y = np.sin(angle)
            # Update radius line endpoint
            radius_line.put_start_and_end_on(ORIGIN, axes.c2p(x, y))
            # Update angle arc
            angle_arc.become(Arc(radius=0.5, start_angle=0, angle=angle, color=YELLOW, stroke_width=2))
            # Update projection lines
            cos_line.put_start_and_end_on(ORIGIN, axes.c2p(x, 0))
            sin_line.put_start_and_end_on(ORIGIN, axes.c2p(0, y))
            # Update labels position
            cos_label.next_to(axes.c2p(x, 0), UP, buff=0.2)
            sin_label.next_to(axes.c2p(0, y), RIGHT, buff=0.2)
            # Update label text with current value
            cos_label.set_value(f"cos(θ) = {x:.2f}")
            sin_label.set_value(f"sin(θ) = {y:.2f}")

        self.play(theta.animate.set_value(TAU), run_time=4, rate_func=linear, update_function=get_projections)
        self.wait(1)