import numpy as np
import matplotlib.pyplot as plt
import os
from sklearn.linear_model import LinearRegression
from week1 import fit_bar, design_matrix
from pathlib import Path

print("Current working directory:", Path.cwd())

data_path = Path("ERT Damage Detection/Assignments/Week01/data/260846_RiddhimaMittal.npz")

print("Full path:", data_path.resolve())
print("File exists:", data_path.exists())

"""D = np.load("ERT Damage Detection/Assignments/Week01/data/260846_RiddhimaMittal.npz")

# C1: Fit with offset=0
result = fit_bar(
    x=D["x"],
    v=D["v"],
    d=D["d"],
    L=D["L"],
    current=D["current"],
    area=D["area"],
    offset=False
)

print("C1 (Without Offset)")
print("Sigma 1:", result["sigma1"], "S/m")
print("Sigma 2:", result["sigma2"], "S/m")


# Calculate predicted voltages

J = D["current"] / D["area"]

A = design_matrix(
    D["x"], D["d"], D["L"], J,
    offset=False
)

rho1 = 1 / result["sigma1"]
rho2 = 1 / result["sigma2"]

theta = np.array([rho1, rho2])

v_predicted = A @ theta

# Calculate residuals in millivolts
residuals = (D["v"] - v_predicted) * 1000

print("\nResiduals (mV):")
print(residuals)

# Plotting residuals
os.makedirs("figures", exist_ok=True)

plt.figure(figsize=(9, 5))

plt.scatter(D["x"], residuals)

plt.axhline(y=0, linestyle="--", color="black")
plt.axvline(x=D["d"], linestyle="--", color="red",
            label="Interface (x = d)")

plt.xlabel("Probe position x (m)")
plt.ylabel("Residual (mV)")
plt.title("Residuals Without Voltage Offset")
plt.legend()
plt.grid(True)

plt.savefig("figures/residuals_no_offset.png", dpi=300)
plt.show()

# C3: Fit with offset=1

result_offset = fit_bar(
    x=D["x"],
    v=D["v"],
    d=D["d"],
    L=D["L"],
    current=D["current"],
    area=D["area"],
    offset=True
)

print("C3 (With Offset)")
print("Sigma 1:", result_offset["sigma1"], "S/m")
print("Sigma 2:", result_offset["sigma2"], "S/m")
print("Voltage offset:", result_offset["v0"], "V")

# Calculate residuals with offset

rho1 = 1 / result_offset["sigma1"]
rho2 = 1 / result_offset["sigma2"]
v0 = result_offset["v0"]

A_offset = design_matrix(
    D["x"], D["d"], D["L"], J,
    offset=True
)

theta_offset = np.array([rho1, rho2, v0])

v_predicted_offset = A_offset @ theta_offset

residuals_offset = (D["v"] - v_predicted_offset) * 1000

# Calculate residual RMS in mV
rms_offset = np.sqrt(np.mean(residuals_offset**2))

print("C3 Residual Analysis")
print("Residual RMS:", rms_offset, "mV")
print("Noise standard deviation:", D["noise_std"] * 1000, "mV")


# Plot residuals with offset

plt.figure(figsize=(9, 5))

plt.scatter(D["x"], residuals_offset)

plt.axhline(y=0, linestyle="--", color="black")
plt.axvline(x=D["d"], linestyle="--", color="red",
            label="Interface (x = d)")

plt.xlabel("Probe position x (m)")
plt.ylabel("Residual (mV)")
plt.title("Residuals With Voltage Offset")
plt.legend()
plt.grid(True)

plt.savefig("figures/residuals_with_offset.png", dpi=300)
plt.show()

# C4: Compare with Scikit-learn

model = LinearRegression()
model.fit(A, D["v"])

print("C4: Scikit-learn")
print("Coefficients:", model.coef_)
print("Intercept:", model.intercept_)

print("\nOur three-parameter fit:")
print(theta_offset)

# Electric fields

E1 = J / result_offset["sigma1"]
E2 = J / result_offset["sigma2"]

print("\nElectric Fields")
print("E1:", E1, "V/m")
print("E2:", E2, "V/m") """
