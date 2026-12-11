"""Reproduce the Week 1 results for 250512_KartikVerma.

Run from the repository root:
python "ERT Damage Detection/Submissions/Week01/250512_KartikVerma Week01/analysis.py"

Requires numpy, matplotlib and scikit-learn.
"""
from pathlib import Path
import json
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
DATA = REPO / "ERT Damage Detection" / "Assignments" / "Week01" / "data" / "250512_KartikVerma.npz"

def design_matrix(x, d, L, J, offset=True):
    c1 = J * np.maximum(d - x, 0.0)
    c2 = J * (L - np.maximum(x, d))
    if offset:
        return np.column_stack((c1, c2, np.ones_like(x)))
    return np.column_stack((c1, c2))

def fit(x, v, d, L, J, offset):
    A = design_matrix(x, d, L, J, offset)
    theta = np.linalg.lstsq(A, v, rcond=None)[0]
    return theta, A @ theta

def main():
    D = np.load(DATA)
    x, v = D["x"], D["v"]
    d, L = float(D["d"]), float(D["L"])
    area, current = float(D["area"]), float(D["current"])
    noise_std = float(D["noise_std"])
    J = current / area

    theta2, pred2 = fit(x, v, d, L, J, False)
    theta3, pred3 = fit(x, v, d, L, J, True)
    r2, r3 = v - pred2, v - pred3
    sigma1_2, sigma2_2 = 1/theta2[0], 1/theta2[1]
    sigma1_3, sigma2_3 = 1/theta3[0], 1/theta3[1]
    rms3 = float(np.sqrt(np.mean(r3**2)))

    # scikit-learn defaults to fit_intercept=True. On the two-column
    # design matrix this adds the same constant offset as the 3-parameter fit.
    lr = LinearRegression()
    lr.fit(design_matrix(x, d, L, J, False), v)

    # Part D: use the offset-fit prediction as the noiseless truth.
    rng = np.random.default_rng(42)
    mu = pred3
    spreads = {}
    for sd in (noise_std, 2 * noise_std):
        estimates = []
        for _ in range(500):
            noisy_v = mu + rng.normal(0.0, sd, size=len(x))
            th, _ = fit(x, noisy_v, d, L, J, True)
            estimates.append(1.0 / th[0])
        spreads[str(sd)] = float(np.std(estimates, ddof=1))

    answers = {
        "sigma1_2param": float(sigma1_2),
        "sigma2_2param": float(sigma2_2),
        "sigma1": float(sigma1_3),
        "sigma2": float(sigma2_3),
        "v0": float(theta3[2]),
        "residual_rms_3param": rms3,
        "sigma1_sklearn": float(1.0 / lr.coef_[0]),
        "sigma2_sklearn": float(1.0 / lr.coef_[1]),
        "E1": float(J / sigma1_3),
        "E2": float(J / sigma2_3),
    }
    (HERE / "answers.json").write_text(json.dumps(answers, indent=2) + "\\n")

    for residual, name, title in [
        (r2, "residuals_2param.png", "Residuals: fit without voltage offset"),
        (r3, "residuals_3param.png", "Residuals: fit with voltage offset"),
    ]:
        fig, ax = plt.subplots(figsize=(7, 4.5))
        ax.scatter(x, residual * 1000, label="Measured − fitted")
        ax.axhline(0, linewidth=1)
        ax.axvline(d, linestyle="--", linewidth=1, label=f"Interface d = {d:.4f} m")
        ax.set_xlabel("Probe position x (m)")
        ax.set_ylabel("Residual (mV)")
        ax.set_title(title)
        ax.grid(True, alpha=0.3)
        ax.legend()
        fig.tight_layout()
        fig.savefig(HERE / "figures" / name, dpi=180)
        plt.close(fig)

    print(json.dumps(answers, indent=2))
    print("Part D standard deviations (S/m):", spreads)

if __name__ == "__main__":
    main()
