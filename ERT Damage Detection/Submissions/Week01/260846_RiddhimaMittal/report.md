# **260846 Riddhima Mittal- Week 1 Assignment**

## **Part A- Physics**
**A1.**
In steady state, the amount of charge flowing in has to be equal to the amount of charge flowing out ie., charge buildup is not possible. Since the sides of the bar are insulated, charge cannot escape and normal component of charge density does not change with time. Hence (∇·J = 0) and charge density remains the same.

**A2.**
At the interface of the two layers, φ is continuous (a sudden jump in φ would need an infinite electric field) and J is continuous (no charge buildup possible).

## **Part C- Fit and Explain**
**C1**
Sigma 1 (σ1): 1.556294 S/m
Sigma 2 (σ2): 0.273318 S/m

Plot in figures/VoltageOffsetFalse

**C2**
The residual plot shows a clear systematic pattern rather than random scatter around zero. Before the interface at (x=d), the residuals are positive (except 2) and generally increase. After the interface, they become predominantly negative and decrease further, reaching approximately −60 mV. The residual RMS is approximately 23.60 mV, whereas the measurement noise standard deviation is only 5 mV. Thus, the residual RMS is about 4.72 times larger than the expected measurement noise. This seems to indicate that there is something missing as the data cannot be explained well.

**C3**
Sigma 1 (σ1): 1.740838 S/m
Sigma 2 (σ2): 0.260112 S/m
Voltage offset (v0): -0.073998 V
Residual RMS: 4.192039 mV
We can see that the residual RMS is 4.192 mV which comparable to the noise standard deviation of 5mV. The residual plot also shows that most of the values are between +7mV and -7mV. Both these results together are a better explanation for the plots and thus the model I would trust.

**C4**
These results (Scikit-learn) match our least-squares solution but Scikit-learn returns the coefficients as [0.574435,3.844494,0.0] and a separate intercept of -0.073998 V, whereas our implementation includes the voltage offset directly as the third coefficient.
This difference occurs because Scikit-learn uses fit_intercept=True by default. Since our design matrix already contains a column of ones to represent the voltage offset, Scikit-learn estimates the offset separately as its intercept, leaving the coefficient of the constant column as zero.
Setting fit_intercept=False makes Scikit-learn estimate all three parameters directly through the design matrix, producing coefficients equivalent to our least-squares solution.

## **Part D- Predict then Check**

### Prediction:
I predict that doubling the measurement noise standard deviation from 5 mV to 10 mV will increase the standard deviation of the estimated conductivity (sigma1) . I expect the uncertainty to increase approximately twofold because the measurement errors have twice the standard deviation. However, the exact ratio may differ due to the finite number of simulated datasets. I will test this prediction using 500 synthetic datasets at each noise level.

I generated 500 fake datasets using the original noise standard deviation and another 500 datasets using twice the original noise standard deviation. Each dataset was fitted using the three-parameter model with a voltage offset.

Standard deviation of estimated σ1 with original noise (5 mV): 0.028979 S/m
Standard deviation of estimated σ1 with double noise (10 mV): 0.057623 S/m
Ratio of the two standard deviations: 1.9884

### Comparison and conclusion:

The standard deviation increased by a factor of approximately 1.99 when the noise was doubled, which is very close to the predicted factor of 2. This agrees with my prediction. It is approximately 2 but not absolute due to the finite size of the fake datasets. The simulation demonstrates that increasing measurement noise increases the uncertainty in the estimated conductivity, with the spread approximately proportional to the noise level.


## **Part E- AI Use and Hygiene**
I had to use ChatGPT to extensively review and debug my Python code (I'm quite new to Python and my code took a lot of dubugging) as well as understand the plots. 

One thing it got wrong was how to write the file path for the file I was working in as well as the C4 part where i had to manually change the offset due to the default settings in Scikit. The assignment specifically required LinearRegression() with its default settings on the design matrix with offset=False.

*Please note* 

The file PartCandD.py contains the code for part C (loads my assigned dataset, performs the two and three-parameter fits, generates the residual plots, compares the results with scikit-learn and calculates the electric fields) and part D (the 500 datsets part).
