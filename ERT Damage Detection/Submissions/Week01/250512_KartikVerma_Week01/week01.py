"""Week 1 assignment: least squares on a two-layer composite bar."""
import numpy as np


def design_matrix(x, d, L, J, offset=True):
    """Return the least-squares design matrix for the two-layer bar.

    Unknowns (in this order): rho1 = 1/sigma1, rho2 = 1/sigma2 and, if
    offset=True, v0.
    """
    x = np.asarray(x, dtype=float)
    col1 = J * np.maximum(d - x, 0.0)
    col2 = J * (L - np.maximum(x, d))
    if offset:
        return np.column_stack((col1, col2, np.ones_like(x)))
    return np.column_stack((col1, col2))


def solve_normal(A, b):
    """Solve min ||A theta - b|| with the normal equations."""
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    return np.linalg.solve(A.T @ A, A.T @ b)


def solve_lstsq(A, b):
    """Solve min ||A theta - b|| with np.linalg.lstsq."""
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    return np.linalg.lstsq(A, b, rcond=None)[0]


def fit_bar(x, v, d, L, current, area, offset=True):
    """Estimate the layer conductivities from probe voltages.

    Returns sigma1, sigma2 [S/m] and v0 [V]. v0 is 0.0 when offset=False.
    """
    J = current / area
    A = design_matrix(x, d, L, J, offset=offset)
    theta = solve_lstsq(A, v)
    rho1, rho2 = theta[:2]
    v0 = float(theta[2]) if offset else 0.0
    return {
        "sigma1": float(1.0 / rho1),
        "sigma2": float(1.0 / rho2),
        "v0": v0,
    }
