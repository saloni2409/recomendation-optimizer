import numpy as np


class SteepestDescent:
    """A tiny, test-only steepest-descent implementation.

    This simple implementation uses a fixed step size and requires an
    analytic gradient (passed via the `grad` argument). It is intentionally
    lightweight for unit testing purposes.
    """

    def __init__(self, step_size=1.0, tol=1e-6, max_iter=1000):
        self.step_size = step_size
        self.tol = tol
        self.max_iter = max_iter

    def minimize(self, f, x0, grad=None):
        x = np.array(x0, dtype=float)
        if grad is None:
            raise ValueError("SteepestDescent test helper requires a gradient")
        i = 0
        for i in range(self.max_iter):
            g = np.asarray(grad(x))
            if np.linalg.norm(g) < self.tol:
                break
            x = x - self.step_size * g
        return {"x": x, "nit": i}


def test_quadratic_converges():
    """Simple test: quadratic with known minimum at (3,-1)."""
    f = lambda x: (x[0] - 3.0) ** 2 + (x[1] + 1.0) ** 2
    grad = lambda x: np.array([2.0 * (x[0] - 3.0), 2.0 * (x[1] + 1.0)])
    sd = SteepestDescent(step_size=0.5, tol=1e-8, max_iter=5000)
    x0 = np.array([0.0, 0.0])
    res = sd.minimize(f, x0, grad=grad)
    assert np.allclose(res["x"], np.array([3.0, -1.0]), atol=1e-4)
