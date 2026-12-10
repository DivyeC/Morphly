from manim import *

class Main(Scene):
    def construct(self):
        # Title
        title = Text("Square Wave: Fourier Series", font_size=36)
        title.to_edge(UP)
        self.play(Write(title))

        # Axes
        axes = Axes(
            x_range=[0, 8, 1],
            y_range=[-1.5, 1.5, 1],
            axis_config={"color": GREY},
            tips=False,
        )
        axes.to_edge(DOWN, buff=0.5)
        self.play(Create(axes))

        # Labels
        x_label = axes.get_x_label(MathTex("t"))
        y_label = axes.get_y_label(MathTex("f(t)"))
        self.play(Write(x_label), Write(y_label))

        # Individual harmonics and their sum
        harmonics_group = VGroup()
        sum_graph = always_redraw(
            lambda: axes.plot(
                lambda x: np.sum([np.sin((2 * k - 1) * x) / (2 * k - 1) for k in range(1, 5)]),
                x_range=[0, 8],
                color=YELLOW,
            )
        )
        self.play(Create(sum_graph))
        harmonics_group.add(sum_graph)

        # Animate individual harmonics building up the square wave
        for k in range(1, 5):
            harmonic = always_redraw(
                lambda x, k=k: np.sin((2 * k - 1) * x) / (2 * k - 1)
            )
            harmonic_graph = always_redraw(
                lambda x, k=k: axes.plot(
                    harmonic,
                    x_range=[0, 8],
                    color=BLUE,
                    stroke_width=4,
                )
            )
            # Fade in each harmonic one by one
            self.play(Transform(sum_graph, harmonic_graph), run_time=1.5)
            harmonics_group.add(harmonic_graph)

        # Final combined graph remains
        self.wait(2)
        self.play(FadeOut(title), FadeOut(axes), FadeOut(x_label), FadeOut(y_label))
        self.wait(1)