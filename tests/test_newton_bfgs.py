import numpy as np
from scipy.optimize import minimize


def test_newton_quadratic():
    A = np.array([[3.0, 0.5], [0.5, 2.0]])
    b = np.array([1.0, 2.0])
    f = lambda x: 0.5 * x.dot(A.dot(x)) - b.dot(x)
    grad = lambda x: A.dot(x) - b
    true_x = np.linalg.solve(A, b)
    x0 = np.zeros(2)
    res = minimize(f, x0, method='BFGS', jac=grad, options={'gtol': 1e-8, 'maxiter': 100})
    assert np.allclose(res.x, true_x, atol=1e-6)


def test_bfgs_quadratic():
    A = np.array([[4.0, 1.0], [1.0, 3.0]])
    b = np.array([1.0, -1.0])
    f = lambda x: 0.5 * x.dot(A.dot(x)) - b.dot(x)
    grad = lambda x: A.dot(x) - b
    true_x = np.linalg.solve(A, b)
    x0 = np.random.randn(2)
    res = minimize(f, x0, method='BFGS', jac=grad, options={'gtol': 1e-8, 'maxiter': 200})
    assert np.allclose(res.x, true_x, atol=1e-6)
