from manim import *
import numpy as np

class Main(Scene):
    def construct(self):
        # Axes
        axes = Axes(
            x_range=[0, 4*PI, PI],
            y_range=[-2, 2, 1],
            x_length=12,
            y_length=5,
            axis_config={"include_numbers": True, "font_size": 24},
            tips=False,
        ).add_coordinates()
        x_label = axes.get_x_axis_label("x")
        y_label = axes.get_y_axis_label("y")
        self.play(Create(axes), Write(x_label), Write(y_label))

        # Square wave (ideal)
        def square_wave(x):
            return 1 if (x % (2*PI)) < PI else -1
        square_graph = axes.plot(square_wave, x_range=[0, 4*PI], color=WHITE, stroke_width=3)
        square_label = MathTex(r"f(x) = \text{square wave}", font_size=36).next_to(axes, UP).shift(LEFT*3)
        self.play(Create(square_graph), Write(square_label))
        self.wait(0.5)

        # Fourier components: first 4 odd harmonics
        colors = [BLUE, GREEN, YELLOW, RED]
        harmonics = []
        sum_graph = None
        sum_label = None
        for n, color in zip([1, 3, 5, 7], colors):
            # nth harmonic
            def harmonic_func(x, n=n):
                return (4/(PI*n)) * np.sin(n*x)
            h_graph = axes.plot(harmonic_func, x_range=[0, 4*PI], color=color, stroke_width=2)
            h_label = MathTex(rf"\frac{{4}}{{\pi {n}}} \sin({n}x)", font_size=30, color=color)
            harmonics.append((h_graph, h_label))

        # Show each harmonic and cumulative sum
        cumulative = None
        for i, (h_graph, h_label) in enumerate(harmonics):
            h_label.next_to(axes, UP).shift(RIGHT*3 + DOWN*i*0.7)
            self.play(Create(h_graph), Write(h_label), run_time=1)
            if cumulative is None:
                cumulative = h_graph.copy()
            else:
                # Add graphs by creating new plot of sum
                def sum_func(x, n=i+1):
                    s = 0
                    for k in range(1, 2*n, 2):
                        s += (4/(PI*k)) * np.sin(k*x)
                    return s
                new_cumulative = axes.plot(sum_func, x_range=[0, 4*PI], color=GOLD, stroke_width=3)
                self.play(Transform(cumulative, new_cumulative), run_time=1)
                cumulative = new_cumulative
            self.wait(0.3)

        # Final approximation label
        approx_label = MathTex(r"f(x) \approx \sum_{k=1,3,5,7} \frac{4}{\pi k} \sin(kx)", font_size=36, color=GOLD).next_to(axes, DOWN)
        self.play(Write(approx_label))
        self.wait(2)