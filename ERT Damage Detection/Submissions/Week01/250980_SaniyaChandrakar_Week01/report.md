# Week 1: Least Squares on a Two-Layer Composite Bar

**Student / ID:** Saniya Chandrakar(`250980_SaniyaChandrakar`)

---
## Part A
**A1.**<br>
At steady state,∇·J=0,since the bar is insulated therefore no current flows from the boundary therefore current flows along x direction hence we can write, dJ/dx=0 which give J = Constant,proved.

**A2.**<br>
At the interface x=d, φ and J are continuous(J because of the above reason and φ because,if not then Δφ≠0 and for this jump E should be infinite,means a sudden jump which cannot be possible hence φ is also continuous.)<br>
As J is continuous J1=J2 therefore,σ1*E1=σ2*E2 therefore E2/E1=σ1/σ2,hence jumps depending on the values of σ.

## Part C

**C1.**<br>
σ1=0.9539833031874702<br>
σ2=0.11415222188942574<br>
Residual RMS (mV) = 24.477379550074936<br>
<img width="922" height="577" alt="image" src="https://github.com/user-attachments/assets/8f919991-8817-458f-b323-54a35d827328" />



**C2.**<br>
By inspecting the residual plot,<br>
The residue is not a random noise,it follows a symmetric trend. For x < 0.02 m they are small, between about −5 mV and +1 mV. They then rise to a peak of about +21.6 mV at x ≈ 0.029 m, just before the interface at x = d = 0.0319 m. After that they fall, crossing zero between x ≈ 0.046 m and 0.055 m, and keep dropping to about −54.5 mV at x ≈ 0.095 m, the last point.<br>
The residual RMS is 24.5 mV, about 4.9 times noise_std (5 mV)

**C3.**<br>
σ1 = 1.0728340075771972<br>
σ2 = 0.11261275246840813<br>
Residual RMS (mV) = 4.370229669411399<br>
v0 (mV) = -58.49443286204181<br>
<br>
<img width="925" height="576" alt="image" src="https://github.com/user-attachments/assets/67e572b0-3439-4e66-8a64-bd81b941ad94" />

The new residual plot shows no trend: the points scatter on both sides of zero with no long runs, and the largest residual is about 11 mV.The RMS of 4.37 mV is close to noise_std = 5 mV (ratio about 0.87),<br>
In the offset=False fit the RMS was 24.5 mV, about 4.9 times noise_std. I trust the offset=True model, because its errors look like pure noise and are about 6 times smaller. It also includes a constant voltage offset, which the data clearly needs.

**C4.**<br>
Fitting LinearRegression() with default settings on design_matrix(x, d, L, J, offset=False) matches offset=True:<br>
Default (fit_intercept=True): coef_ = [0.932111, 8.879989], intercept_ = −0.058494<br>
fit_intercept=False: coef_ = [1.048236, 8.60232], intercept_ = 0<br>

The setting that explains it is fit_intercept=True, which is the default. It makes scikit-learn add its own constant term to the model, which plays the same role as v0.<br>

Using E = J/σ where J = 10 A/m^2<br>
E1 = 9.321106461365074 V/m<br>
E2 = 88.79988971768854 V/m<br>

## Part D
Prediction:<br>
If the probe noise doubles, the spread of my estimate of σ1 will approximately double, a factor of about 2. The least-squares estimate of ρ1 is linear in the measured voltages, and σ1 = 1/ρ1 is nearly linear for small errors.<br>
<br>
Check:<br>
| Noise | Std of σ̂1 (S/m) |
|---|---|
| noise_std = 0.005 V | 0.01726 |
| 2 × noise_std = 0.010 V | 0.03153 |<br>

The ratio is 0.03153 / 0.01726 = 1.83.<br>

Learning:<br>
The result agrees with my prediction that the spread roughly doubles, but the ratio is 1.83, about 9% below 2. I think this is mostly sampling error. A second, smaller reason is that σ1 = 1/ρ1 is not exactly linear in ρ1, so the doubling holds only approximately.<br>
The main conclusion is that the spread of σ1 grows in proportion to the noise, so halving the noise would halve the uncertainty in σ1.<br>

## Part E
Firstly I used AI to extract the data from .npz file,then I took it's help for writing equation as I was not familiar with .md file formats.The function coding thing I did all on myself as I had basic ideas of python but for getting figure plots and script part,I didn't knew from where to do it for that I took the help of Claude which gave me cell by cell code for Colab.
