import numpy as np
from scipy.optimize import least_squares

# Step 1.1: Load the fluorescence signal from a text file
# Assume the text file contains one column of data (fluorescence signal)
fluorescence_signal = np.loadtxt("fluorescence_signal.txt")

# Step 1.2: Define the known PAH signals (as an example)
# Replace these with real fluorescence spectra from the PAHs
PAH_signals = np.array([
    [1, 2, 3, 4],  # PAH 1
    [2, 3, 4, 5],  # PAH 2
    [3, 4, 5, 6]   # PAH 3
])

# Step 1.3: Define the residual function to minimize
def residuals(coefficients, PAH_signals, measured_signal):
    estimated_signal = coefficients @ PAH_signals
    return estimated_signal - measured_signal

# Step 1.4: Optimize the coefficients for mixtures
# Mixture A: Only 1 PAH
coefficients_A = least_squares(residuals, x0=[1, 0, 0], args=(PAH_signals, fluorescence_signal)).x

# Mixture B: Combination of 2 PAHs
coefficients_B = least_squares(residuals, x0=[1, 1, 0], args=(PAH_signals, fluorescence_signal)).x

# Mixture C: Combination of 3 PAHs
coefficients_C = least_squares(residuals, x0=[1, 1, 1], args=(PAH_signals, fluorescence_signal)).x

# Print results
print(f"Mixture A coefficients: {coefficients_A}")
print(f"Mixture B coefficients: {coefficients_B}")
print(f"Mixture C coefficients: {coefficients_C}")
