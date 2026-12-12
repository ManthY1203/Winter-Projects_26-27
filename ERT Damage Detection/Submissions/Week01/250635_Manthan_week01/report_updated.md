# Week 1: Least squares on a two-layer composite bar

ID: 250635_ManthanSuryawanshi

## Part A: Physics

**A1. Why is J the same in both layers?**
In steady state, charge does not accumulate, so ∇·J = 0. The sides are insulated, so J has only an
x-component and ∇·J reduces to dJ/dx = 0. Hence J = I/A is constant along the whole bar, in both layers,
whatever σ1 and σ2 are.

**A2. What is continuous at x = d?**
- φ is continuous. A jump in φ would mean an infinite electric field at the interface.
- J is continuous, from A1.
- E jumps, because E = J/σ and σ changes across the interface.

Since J = σ1 E1 = σ2 E2, we get **E2/E1 = σ1/σ2**.
With my fit this is 65.50 / 7.666 ≈ 8.54, so the field in layer 2 is about 8.5 times larger.

## Part C: Fit and explain

Data: d = 0.0382 m, L = 0.1 m, A = 1e-4 m², I = 1 mA (J = 10 A/m²), noise_std = 5 mV, 25 probes.

### C1. Fit without offset (offset=False)

- σ1 = **1.6289 S/m**, σ2 = **0.14745 S/m**
- Residual RMS = 50.63 mV

![Residuals, no offset](figures/residuals_offset_False.png)

### C2. Is the pattern random?

No, the residuals have a clear systematic pattern. They range from −31.2 mV to +105.1 mV, and the RMS is
50.6 mV, about **10 times** noise_std (5 mV). If this were only noise, nearly all points would lie within
about ±10 mV. The shape in the plot:
- The residuals start at about +18 mV at x ≈ 0.008 m.
- They fall to a minimum of about −31 mV near x ≈ 0.04 m, close to the interface (d = 0.0382 m).
- They then rise steadily to about +105 mV at x ≈ 0.0976 m.
- The mean residual is about −5.8 mV for x < d and +45.0 mV for x > d.

The misfit grows smoothly with x instead of scattering about zero, so the model is missing something.

### C3. Fit with offset (offset=True)

- σ1 = **1.3045 S/m**, σ2 = **0.15267 S/m**, v0 = **0.1121 V**
- Residual RMS = **4.874 mV**, which is 0.97 × noise_std (5 mV)

![Residuals, with offset](figures/residuals_offset_True.png)

The residuals now lie between −8.5 mV and +8.9 mV with no trend (mean −0.4 mV for x < d, +0.3 mV for
x > d), and their RMS matches the stated noise. **I trust the offset model.** It is the only one whose
residuals look like pure noise, and the missing term was a constant 0.112 V added to every reading.
Leaving it out biased σ1 from 1.30 to 1.63 S/m (about 25 %), because the fit stretched ρ1 and ρ2 to absorb
the offset.

### C4. scikit-learn

`LinearRegression()` with default settings on `design_matrix(..., offset=False)` gives
σ1 = 1.3045 S/m and σ2 = 0.15267 S/m, plus an intercept of 0.1121 V. This **agrees with my offset fit**,
not with my no-offset fit.
The setting that explains it is `fit_intercept=True` (the default): sklearn adds its own constant column,
which is exactly the v0 term. With `fit_intercept=False` it gives σ1 = 1.6289 and σ2 = 0.14745, matching
my no-offset fit.

### Fields (from the offset fit)

E1 = J/σ1 = **7.666 V/m**, E2 = J/σ2 = **65.50 V/m**.

## Part D: Predict, then check

**My prediction** (committed in `predictions.md` before running any simulation):
If the probe noise doubles, the spread of my estimate of σ1 would roughly **double** (grow by a factor of about 2). Reasoning: ρ̂1 is a linear function of the measured voltages, so std(ρ̂1) scales directly with the noise. Since σ1 = 1/ρ1, std(σ̂1) ≈ σ1² · std(ρ̂1) for small relative errors, so it also doubles.

**Check.** I used the offset fit as the truth, generated 500 fake datasets at my 25 probe positions, fitted
each with offset=True, and took the standard deviation of the 500 values of σ̂1.

| Noise | std(σ̂1) [S/m] |
|---|---|
| 1 × noise_std (5 mV) | 0.02248 |
| 2 × noise_std (10 mV) | 0.04315 |

The ratio is **1.92**.

**What I learned.** The simulation agrees with the "it doubles" argument: ρ̂1 is a linear function of the
data, so its spread scales directly with the noise, and σ̂1 = 1/ρ̂1 has std ≈ σ1² · std(ρ̂1), which is
also proportional to the noise. The measured ratio of 1.92 is slightly below 2. I first expected the 1/ρ
nonlinearity to push it slightly above 2, but the sampling error of a standard deviation from 500 samples
is about 3 %, which gives roughly ±0.09 on the ratio. So 1.92 is within about one standard error of 2, and
the difference is simulation noise, not a real effect. The relative spread is only about 1.7 % at the
original noise level (0.0225 / 1.30), so the linear approximation is very good here.

## Part E: AI use

I used Claude for:
- Checking the physics answers in Part A.
- Writing a first version of the least-squares code and the analysis script.
- Running the Monte Carlo and drafting the explanations in this report.

One thing it got wrong: its first code snippet used the wrong function signatures for my `week01.py`
(it assumed `design_matrix(x, d, L, area, current, ...)` when the template takes `J`, and it did not know
`fit_bar` returns a dict), so I had to have it redo the functions once the template was uploaded. It also
guessed the Monte Carlo ratio would come out slightly above 2, but the simulation gave 1.92. I checked
that against the sampling error instead of trusting the guess.
