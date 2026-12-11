# Week 1 — Least squares on a two-layer composite bar

**Student ID:** 250512_KartikVerma  
**Dataset:** `250512_KartikVerma.npz`

## Part A — Physics

**A1. Why is the current density the same in both layers?**

In steady state, charge conservation gives ∇·J = 0. Since the sides are insulated, current can flow only in the x-direction, so the one-dimensional current density has zero spatial derivative and is constant along the bar. Therefore, the current density is the same in both layers.

**A2. Interface continuity**

At the interface x = d, the potential φ is continuous and the normal component of current density J is continuous, by continuity of potential and charge conservation. The electric field E generally jumps because the conductivity changes. From J = σE on each side,

E₂/E₁ = σ₁/σ₂.

## Part C — Fit and explain

The dataset has 25 probe measurements, d = 0.056400 m, L = 0.100 m, current I = 0.002000 A, area A = 0.0001 m², and probe-noise standard deviation 5.000 mV. Thus J = I/A = 20.000 A/m².

### C1. Fit without an offset

Using the two-column design matrix (offset=False), the fitted conductivities are:

- σ₁ = **2.146182200 S/m**
- σ₂ = **0.329943647 S/m**

Residual plot: [Residuals without offset](figures/residuals_2param.png)

### C2. Residual pattern without an offset

The residuals are not consistent with small zero-mean noise around the whole bar. Their RMS is **48.309 mV**, about **9.66 times** the stated noise standard deviation (5.000 mV). The largest positive residual is **114.970 mV** and the most negative is **-59.034 mV**. The mean residual for probes before the interface is **-9.805 mV**, while after the interface it is **48.423 mV**. This systematic positive shift, especially in the second layer, indicates that the no-offset model is missing a constant voltage offset.

### C3. Fit with an offset

Adding a constant v₀ gives:

- σ₁ = **1.662825260 S/m**
- σ₂ = **0.361494535 S/m**
- v₀ = **0.146471577 V**
- Residual RMS = **4.144 mV**

Residual plot: [Residuals with offset](figures/residuals_3param.png)

The residual RMS is **0.829 times** the stated noise standard deviation. The offset model is more credible for these measurements because it removes the large systematic residual shift and reduces the RMS substantially, to a level comparable with the stated probe noise.

### C4. scikit-learn LinearRegression

Using `LinearRegression()` with its default settings on the two-column design matrix gives:

- σ₁ = **1.662825260 S/m**
- σ₂ = **0.361494535 S/m**
- Intercept = **0.146471577 V**

It agrees with the **three-parameter offset fit**. The reason is that `LinearRegression()` defaults to `fit_intercept=True`, so it estimates a constant intercept even though the supplied design matrix has only two columns.

The electric fields from the offset fit, for `answers.json`, are E₁ = J/σ₁ = **12.027722024 V/m** and E₂ = J/σ₂ = **55.325870915 V/m**.

## Part D — Predict, then check

**Prediction (committed before simulation):** I predicted that doubling the probe-noise standard deviation would approximately double the spread of σ̂₁. The reason is that least-squares parameter uncertainty scales approximately linearly with measurement-noise standard deviation; the reciprocal transformation σ₁ = 1/ρ₁ has the same first-order scaling for small uncertainty.

For the check, I used the offset-fit prediction as the noiseless signal, generated 500 independent noisy datasets at the original probe positions for each noise level, and refitted each dataset with the offset model. I used a fixed random seed (42) for reproducibility.

- At noise std = **5.000 mV**, the sample standard deviation of σ̂₁ was **0.015161314 S/m**.
- At noise std = **10.000 mV**, the sample standard deviation of σ̂₁ was **0.031084227 S/m**.
- Observed spread ratio (doubled/original) = **2.050**.

The simulation shows that the spread approximately doubles, consistent with the prediction (small deviations are expected from finite Monte Carlo sampling and the nonlinear reciprocal conversion).

## Part E — AI use and hygiene

I used ChatGPT to help interpret the assignment instructions, draft and check the least-squares implementation, organize the report, and review the interpretation of the results. I independently checked the dataset fields, reran the calculations using the supplied dataset, and inspected the residual plots. One important detail I checked was scikit-learn's default `fit_intercept=True`: although the design matrix has only two columns, the default model adds an intercept, so it agrees with the offset fit rather than the no-offset fit.
