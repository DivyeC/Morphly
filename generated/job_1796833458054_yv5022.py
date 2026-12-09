from manim import *

class Main(Scene):
    def construct(self):
        # Lorenz attractor parametric equations
        lorenz_eqs = MathTex(
            r"\dot{x} = \sigma(y - x)",
            r"\dot{y} = x(\rho - z) - y",
            r"\dot{z} = xy - \beta z",
            font_size=36
        ).arrange(DOWN, aligned_edge=LEFT).shift(UP * 2.5)

        # Parameters
        params = MathTex(
            r"\sigma = 10, \rho = 28, \beta = 8/3",
            font_size=36
        ).next_to(lorenz_eqs, DOWN, buff=0.5)

        # Title
        title = Text("Lorenz Strange Attractor", font_size=48).to_edge(UP)

        self.play(Write(title), Write(lorenz_eqs), Write(params))

        # 3D coordinate system
        axes = ThreeDAxes(
            x_range=[-20, 20, 5],
            y_range=[-20, 20, 5],
            z_range=[0, 30, 5],
            x_length=12,
            y_length=12,
            z_length=12,
        )

        # Generate Lorenz attractor trajectories
        # Using the classic Lorenz system parameters
        config = {
            "sigma": 10.0,
            "rho": 28.0,
            "beta": 8/3,
        }

        trajectories = []
        for _ in range(3):
            # Start points around the attractor
            start_x = np.random.uniform(-10, 10)
            start_y = np.random.uniform(-10, 10)
            start_z = np.random.uniform(20, 25)

            points = []
            x, y, z = start_x, start_y, start_z

            for t in np.arange(0, 50, 0.01):
                # Lorenz equations (Euler method)
                dx = config["sigma"] * (y - x) * 0.01
                dy = (x * (config["rho"] - z) - y) * 0.01
                dz = (x * y - config["beta"] * z) * 0.01

                x += dx
                y += dy
                z += dz

                # Clip z to visible range
                z = max(0, min(30, z))
                points.append(axes.c2p(x, y, z))

            if len(points) > 1:
                trajectory = VMobject(color=YELLOW)
                trajectory.set_points_as_corners([points[0]] + points[1:])
                trajectories.append(trajectory)

        # Add axes and trajectories
        self.play(Create(axes))
        for traj in trajectories:
            self.play(Create(traj), run_time=2, lag_ratio=0.1)

        # Rotating camera around the attractor
        self.play(
            self.camera.frame.animate.move_to([0, 0, 0]),
            run_time=1
        )

        # Rotate view
        self.play(
            self.camera.frame.animate.rotate(PI / 4, axis=UP),
            self.camera.frame.animate.rotate(PI / 6, axis=RIGHT),
            run_time=3
        )

        self.wait(1)