from manim import *

class Main(Scene):
    def construct(self):
        # Setup axes
        axes = Axes(
            x_range=[-1.5, 1.5, 0.5],
            y_range=[-1.5, 1.5, 0.5],
            axis_config={"include_tip": True}
        )
        axes_labels = axes.get_axis_labels(x_label="x", y_label="y")
        
        # Unit circle
        circle = Circle(radius=1, color=BLUE)
        
        # Dot on circle
        dot = Dot(color=RED)
        
        # Angle tracker
        theta_tracker = ValueTracker(0)
        
        # Moving point on circle
        moving_dot = always_redraw(lambda: dot.move_to(
            np.array([np.cos(theta_tracker.get_value()), np.sin(theta_tracker.get_value()), 0])
        ))
        
        # Cosine projection line (horizontal)
        cos_line = always_redraw(lambda: Line(
            ORIGIN,
            np.array([np.cos(theta_tracker.get_value()), 0, 0]),
            color=GREEN
        ))
        
        # Sine projection line (vertical)
        sin_line = always_redraw(lambda: Line(
            np.array([np.cos(theta_tracker.get_value()), 0, 0]),
            np.array([np.cos(theta_tracker.get_value()), np.sin(theta_tracker.get_value()), 0]),
            color=YELLOW
        ))
        
        # Radius line
        radius_line = always_redraw(lambda: Line(
            ORIGIN,
            np.array([np.cos(theta_tracker.get_value()), np.sin(theta_tracker.get_value()), 0]),
            color=WHITE
        ))
        
        # Labels
        cos_label = always_redraw(lambda: MathTex(r"\cos(\theta)", font_size=36).next_to(cos_line, DOWN, buff=0.1))
        sin_label = always_redraw(lambda: MathTex(r"\sin(\theta)", font_size=36).next_to(sin_line, RIGHT, buff=0.1))
        
        # Angle arc
        angle_arc = always_redraw(lambda: Arc(
            radius=0.4,
            start_angle=0,
            angle=theta_tracker.get_value(),
            color=PURPLE
        ))
        
        theta_label = always_redraw(lambda: MathTex(r"\theta", font_size=36).move_to(
            0.6 * np.array([np.cos(theta_tracker.get_value()/2), np.sin(theta_tracker.get_value()/2), 0])
        ))
        
        # Add everything
        self.add(axes, axes_labels, circle, moving_dot, cos_line, sin_line, radius_line, angle_arc, theta_label, cos_label, sin_label)
        
        # Animate rotation
        self.play(theta_tracker.animate.set_value(2 * PI), run_time=4, rate_func=linear)
        self.wait(1)