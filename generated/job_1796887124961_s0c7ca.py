from manim import *
import numpy as np

def lorenz(p, sigma=10.0, rho=28.0, beta=8.0/3.0):
    x, y, z = p
    return np.array([sigma * (y - x), x * (rho - z) - y, x * y - beta * z])

def trajectory(p0, steps=4000, dt=0.005):
    pts = np.empty((steps, 3))
    p = np.array(p0, dtype=float)
    for i in range(steps):
        k1 = lorenz(p)
        k2 = lorenz(p + 0.5 * dt * k1)
        k3 = lorenz(p + 0.5 * dt * k2)
        k4 = lorenz(p + dt * k3)
        p = p + dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6.0
        pts[i] = p
    return pts

class Main(Scene):
    def construct(self):
        self.set_camera_orientation(phi=75 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(
            x_range=[-3, 3], y_range=[-3, 3], z_range=[-2.5, 2.5],
            x_length=6, y_length=6, z_length=5
        )
        title = Text("Lorenz Strange Attractor", font_size=40).to_edge(UP)
        self.add_fixed_in_frame_mobjects(title)

        colors = [RED, BLUE, YELLOW, GREEN, PURPLE]
        starts = [(0.1, 0.0, 0.0), (0.1001, 0.0, 0.0), (1.0, 1.0, 1.0),
                  (5.0, 5.0, 20.0), (0.0, 1.0, 0.0)]

        trajs = VGroup()
        for c, s in zip(colors, starts):
            pts = trajectory(s)
            pts[:, 0] *= 0.12
            pts[:, 1] *= 0.12
            pts[:, 2] = (pts[:, 2] - 25.0) * 0.08
            vm = VMobject(stroke_color=c, stroke_width=2, stroke_opacity=0.9)
            vm.set_points_as_corners(pts)
            trajs.add(vm)

        self.add(axes)
        self.play(Write(title))
        self.begin_ambient_camera_rotation(rate=0.25)
        self.play(Create(trajs, run_time=6, rate_func=linear))
        self.wait(6)
        self.stop_ambient_camera_rotation()
        self.wait(1)