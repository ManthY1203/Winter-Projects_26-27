"""Week 1 analysis: fits, residual plots, sklearn check, Monte Carlo, answers.json.

Run from this folder:  python analysis.py [path/to/ID.npz]
Default data path assumes Submissions/Week01/<ID>_Week01/ inside the repo.
"""
import sys, json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from week01 import design_matrix, fit_bar

HERE = Path(__file__).resolve().parent
ID = "250635_ManthanSuryawanshi"
DATA = Path(sys.argv[1]) if len(sys.argv) > 1 else \
    HERE / ".." / ".." / ".." / "Assignments" / "Week01" / "data" / f"{ID}.npz"

D = np.load(DATA)
x, v = D["x"], D["v"]
d, L, area, I, noise_std = (float(D[k]) for k in ["d", "L", "area", "current", "noise_std"])
J = I / area
(HERE / "figures").mkdir(exist_ok=True)


def residuals(offset):
    f = fit_bar(x, v, d, L, I, area, offset=offset)
    theta = [1 / f["sigma1"], 1 / f["sigma2"]] + ([f["v0"]] if offset else [])
    A = design_matrix(x, d, L, J, offset=offset)
    return f, v - A @ np.array(theta)


# ---- C1 / C3: fits and residual plots -------------------------------------
fits = {}
for off in (False, True):
    f, r = residuals(off)
    rms = float(np.sqrt(np.mean(r ** 2)))
    fits[off] = (f, rms)
    print(f"offset={off}: sigma1={f['sigma1']:.5f} sigma2={f['sigma2']:.5f} "
          f"v0={f['v0']:.5f} rms={rms*1e3:.3f} mV (noise_std={noise_std*1e3:.1f} mV)")
    print(f"  residual min/max [mV]: {r.min()*1e3:.1f} / {r.max()*1e3:.1f}; "
          f"mean x<d: {r[x<d].mean()*1e3:.1f}, mean x>d: {r[x>d].mean()*1e3:.1f}")
    plt.figure(figsize=(6, 3.8))
    plt.plot(x, r * 1e3, "o")
    plt.axvline(d, color="k", ls="--", label="interface x = d")
    plt.axhline(0, color="gray", lw=0.6)
    plt.xlabel("x [m]"); plt.ylabel("residual v - v_hat [mV]")
    plt.title(f"Residuals, offset={off}"); plt.legend(); plt.tight_layout()
    plt.savefig(HERE / "figures" / f"residuals_offset_{off}.png", dpi=130)
    plt.close()

f2, rms2 = fits[False]
f3, rms3 = fits[True]

# ---- C4: scikit-learn -------------------------------------------------------
A2 = design_matrix(x, d, L, J, offset=False)
sk = LinearRegression().fit(A2, v)                      # defaults: fit_intercept=True
sk_noint = LinearRegression(fit_intercept=False).fit(A2, v)
print("sklearn default      sigma:", 1 / sk.coef_, "intercept:", sk.intercept_)
print("sklearn no intercept sigma:", 1 / sk_noint.coef_)

# ---- Part D: Monte Carlo ---------------------------------------------------
rng = np.random.default_rng(0)
A3 = design_matrix(x, d, L, J, offset=True)
truth = A3 @ np.array([1 / f3["sigma1"], 1 / f3["sigma2"], f3["v0"]])


def sigma1_spread(noise, n=500):
    s1 = [fit_bar(x, truth + rng.normal(0, noise, len(x)), d, L, I, area, True)["sigma1"]
          for _ in range(n)]
    return float(np.std(s1))


sd1, sd2 = sigma1_spread(noise_std), sigma1_spread(2 * noise_std)
print(f"MC std(sigma1): 1x noise = {sd1:.5f}, 2x noise = {sd2:.5f}, ratio = {sd2/sd1:.3f}")

# ---- answers.json ----------------------------------------------------------
answers = {
    "sigma1_2param": f2["sigma1"], "sigma2_2param": f2["sigma2"],
    "sigma1": f3["sigma1"], "sigma2": f3["sigma2"], "v0": f3["v0"],
    "residual_rms_3param": rms3,
    "sigma1_sklearn": float(1 / sk.coef_[0]), "sigma2_sklearn": float(1 / sk.coef_[1]),
    "E1": J / f3["sigma1"], "E2": J / f3["sigma2"],
}
(HERE / "answers.json").write_text(json.dumps(answers, indent=2))
print(json.dumps(answers, indent=2))
