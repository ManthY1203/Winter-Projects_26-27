# Part D prediction

**Question.** If the probe noise doubled, how would the spread of my estimate of σ1 change?

**Prediction.** It would roughly **double** (grow by a factor of about 2).

**Reasoning.** The least-squares estimate of ρ1 is a linear function of the measured voltages, so noise of
a given size in the data produces a spread in ρ̂1 of proportional size. Doubling the noise doubles
std(ρ̂1). Since σ1 = 1/ρ1, for small relative errors std(σ̂1) ≈ σ1² · std(ρ̂1), so the spread of σ̂1 also
doubles. The 1/ρ nonlinearity should only change this slightly, because the relative spread is small.
