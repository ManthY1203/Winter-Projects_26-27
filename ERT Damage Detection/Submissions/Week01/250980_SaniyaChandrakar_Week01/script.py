"""
Original file is located at
    https://colab.research.google.com/drive/1f243WWcJst39ILpsXEn1Iiu2FeyrbmJW
"""
#Cell 1
import matplotlib
matplotlib.use('Agg')
import sys, os, json
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.linear_model import LinearRegression

filename = "250980_SaniyaChandrakar.npz"
data_path = Path("../../../Assignments/Week01/data") / filename

# If running in Google Colab (file uploaded through the folder icon)
if not data_path.exists():
    data_path = Path("/content") / filename
# Same folder as the notebook
if not data_path.exists():
    data_path = Path(filename)

from week01 import design_matrix, solve_lstsq, solve_normal, fit_bar

D = np.load(data_path)
print(D.files)

x, v = D["x"], D["v"]
d, L = float(D["d"]), float(D["L"])
current, area = float(D["current"]), float(D["area"])
noise_std = float(D["noise_std"])
J = current / area
os.makedirs("figures", exist_ok=True)
print("d =", d, " L =", L, " J =", J, " noise_std =", noise_std)

def fit(offset):
    """Fit the bar; returns design matrix, theta = (rho1, rho2[, v0]), residuals (V) and RMS (V)."""
    A = design_matrix(x, d, L, J, offset=offset)
    theta = solve_lstsq(A, v)
    res = v - A @ theta
    return A, theta, res, float(np.sqrt(np.mean(res ** 2)))

def plot_residuals(res, title, filename):
    plt.figure(figsize=(7, 4))
    plt.plot(x, res * 1000, "o")                      # residuals in mV
    plt.axvline(d, color="r", linestyle="--", label=f"x = d ({d} m)")
    plt.axhline(0, color="gray", linewidth=0.8)
    plt.xlabel("x (m)")
    plt.ylabel("residual v - v_hat (mV)")
    plt.title(title)
    plt.legend()
    plt.savefig(f"figures/{filename}", dpi=150)       # save before show
    plt.show()

#Cell 2
A0, theta0, res0, rms0 = fit(offset=False)
A1, theta1, res1, rms1 = fit(offset=True)
sigma1_2, sigma2_2 = 1 / theta0[0], 1 / theta0[1]
sigma1, sigma2, v0 = 1 / theta1[0], 1 / theta1[1], theta1[2]

plot_residuals(res0, "Residuals, offset=False", "residuals_no_offset.png")
plot_residuals(res1, "Residuals, offset=True", "residuals_offset.png")

print("C1 offset=False: sigma1 =", sigma1_2, " sigma2 =", sigma2_2, " RMS (mV) =", rms0 * 1000)
print("C2 largest +:", res0.max() * 1000, "mV at x =", x[res0.argmax()])
print("C2 largest -:", res0.min() * 1000, "mV at x =", x[res0.argmin()])
print("C2 mean x<d:", res0[x < d].mean() * 1000, " mean x>=d:", res0[x >= d].mean() * 1000, "(mV)")
print("C3 offset=True : sigma1 =", sigma1, " sigma2 =", sigma2, " v0 =", v0, " RMS (mV) =", rms1 * 1000)
print("C3 max |residual| (mV) =", np.abs(res1).max() * 1000)

#Cell 3
m = LinearRegression().fit(A0, v)
m_no = LinearRegression(fit_intercept=False).fit(A0, v)
print("C4 default coef_ =", m.coef_, " intercept_ =", m.intercept_)
print("C4 fit_intercept=False coef_ =", m_no.coef_)

#Cell 4
answers = {
    "sigma1_2param": float(sigma1_2),
    "sigma2_2param": float(sigma2_2),
    "sigma1": float(sigma1),
    "sigma2": float(sigma2),
    "v0": float(v0),
    "residual_rms_3param": rms1,
    "sigma1_sklearn": float(1 / m.coef_[0]),
    "sigma2_sklearn": float(1 / m.coef_[1]),
    "E1": float(J / sigma1),
    "E2": float(J / sigma2),
}
with open("answers.json", "w") as f:
    json.dump(answers, f, indent=2)
print("answers.json:", answers)

#Cell 5
rng = np.random.default_rng(0)
v_true = A1 @ theta1                         # truth = the offset fit


def spread_of_sigma1(noise, n=500):
    est = [1 / solve_lstsq(A1, v_true + rng.normal(0, noise, len(x)))[0] for _ in range(n)]
    return float(np.std(est, ddof=1))


s1x = spread_of_sigma1(noise_std)
s2x = spread_of_sigma1(2 * noise_std)
print("D std of sigma1 at noise_std   :", s1x)
print("D std of sigma1 at 2*noise_std :", s2x)
print("D ratio                        :", s2x / s1x)