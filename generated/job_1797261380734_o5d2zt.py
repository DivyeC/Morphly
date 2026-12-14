from manim import *

class Main(Scene):
    def construct(self):
        # Title
        title = Text("Riemann Zeta Critical Strip", font_size=36)
        title.to_edge(UP)
        self.play(Write(title))

        # Axes: Real axis horizontal, Imaginary axis vertical
        axes = Axes(
            x_range=[0, 2, 0.5],
            y_range=[-15, 15, 5],
            axis_config={"color": GREY},
            tips=False,
        )
        axes.move_to(DOWN * 0.8)
        self.play(Create(axes))

        # Labels
        real_label = MathTex("Re(s)", font_size=30).next_to(axes.x_axis, RIGHT)
        imag_label = MathTex("Im(s)", font_size=30).next_to(axes.y_axis, UP)
        self.play(Write(real_label), Write(imag_label))

        # Critical line Re(s) = 1/2 as vertical line
        critical_line = axes.get_vertical_line(
            x_value=0.5, color=TEAL, stroke_width=3
        )
        critical_label = MathTex("Re(s) = \\frac{1}{2}", font_size=30).next_to(critical_line, LEFT)
        self.play(Create(critical_line), Write(critical_label))

        # Non-trivial zeros on the critical line (first few famous zeros)
        # Known imaginary parts of non-trivial zeros near the origin
        zeros_data = [
            (0.5, 14.135, "γ₁"),
            (0.5, -14.135, "γ̄₁"),
            (0.5, 21.022, "γ₂"),
            (0.5, -21.022, "γ̄₂"),
        ]

        spirals = VGroup()
        zero_labels = VGroup()

        for real, imag, label_text in zeros_data:
            # Point on critical line
            point = axes.c2p(real, imag)
            # Spiral vector that grows outward
            spiral = always_redraw(
                lambda r=real, i=imag: ParametricFunction(
                    lambda t: axes.c2p(
                        r + 0.2 * t * np.cos(t * 3),
                        i + 0.2 * t * np.sin(t * 3)
                    ),
                    t_range=[0, 1],
                    color=YELLOW,
                    stroke_width=2,
                )
            )
            # Glow effect: always_redraw a glowing circle/ring
            glow = always_redraw(
                lambda p=point: Circle(
                    radius=0.15 + 0.05 * np.sin(self.time * 3),
                    color=GOLD,
                    stroke_width=2,
                    fill_opacity=0.4,
                ).move_to(p)
            )
            # Label
            label = MathTex(label_text, font_size=24).next_to(point, RIGHT)

            spirals.add(spiral)
            zero_labels.add(label)

        # Animate spirals growing and labels appearing
        for sp in spirals:
            self.play(Create(sp), run_time=1.5, lag_ratio=0.3)
        for lbl in zero_labels:
            self.play(Write(lbl), run_time=0.8)

        # Fade out axes and labels to keep focus on zeros
        self.play(
            FadeOut(axes),
            FadeOut(real_label),
            FadeOut(imag_label),
            FadeOut(critical_line),
            FadeOut(critical_label),
            title.animate.to_edge(UP),
        )

        # Final display of zeros with subtle glow animation
        self.play(
            *[
                sp.animate.set_color(YELLOW).set_stroke(width=3)
                for sp in spirals
            ],
            *[
                lbl.animate.set_color(GOLD).scale(1.2)
                for lbl in zero_labels
            ],
            run_time=2,
        )
        self.wait(1)