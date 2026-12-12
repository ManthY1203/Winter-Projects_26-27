import numpy as np
def design_matrix(x, d, L, J, offset=True):
    """Return the least-squares design matrix for the two-layer bar.

    Unknowns (in this order): rho1 = 1/sigma1, rho2 = 1/sigma2 and, if offset=True, v0.
    Column 1: J * max(d - x, 0)
    Column 2: J * (L - max(x, d))
    Column 3: all ones (only if offset=True)
    Hint: np.maximum and np.column_stack.
    x  : probe positions [m], any order
    d  : interface position [m]
    L  : bar length [m]; the end x = L is grounded
    J  : current density I/A [A/m^2]
    Returns an array of shape (len(x), 2) or (len(x), 3).
    """

    x = np.asarray(x, dtype=float)
    col1 = J*np.maximum(d - x, 0.0)
    col2 = J*(L - np.maximum(x, d))
    cols = [col1, col2]
    if offset:
        cols.append(np.ones_like(x))
    return np.column_stack(cols)


def solve_normal(A, b):
    """Solve min ||A theta - b|| with the normal equations (A^T A) theta = A^T b.
    Use np.linalg.solve, not lstsq or inv."""
    A1 = np.asarray(A, dtype=float)
    B = np.asarray(b, dtype=float)
    theta = np.linalg.solve(A1.T@A1,A1.T@B)
    return theta   


def solve_lstsq(A, b):
    """Solve min ||A theta - b|| with np.linalg.lstsq."""

    A1 = np.asarray(A,dtype=float)
    B = np.asarray(b,dtype=float)
    theta = np.linalg.lstsq(A1,B,rcond=None)[0]
    return theta


def fit_bar(x, v, d, L, current, area, offset=True):
    """Estimate the layer conductivities from probe voltages.

    Returns a dict with keys 'sigma1', 'sigma2' [S/m] and 'v0' [V]
    ('v0' must be 0.0 when offset=False). Use solve_lstsq.
    """

    J = float(current) / float(area)
    M = design_matrix(x, d, L, J, offset)
    V = np.asarray(v, dtype=float)
    s = solve_lstsq(M, V)
    n1 = s[0]
    n2 = s[1]
    s1 = float(1.0 / n1)
    s2 = float(1.0 / n2)
    if offset:
        v0 = float(s[2]) 
    else:
        v0 = 0.0
    return {"sigma1": s1, "sigma2": s2, "v0": v0}
    