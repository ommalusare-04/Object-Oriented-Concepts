# Healthcare Analysis
# Columns: Patient 1, Patient 2, Patient 3
# Rows: Three heart rate readings

import numpy as np

heart_rate = np.array([
    [72, 80, 85],
    [72, 72, 84],
    [82, 85, 90]
])

# Patient-wise average heart rate
print(heart_rate.mean(axis=0))

# highest heart rate of each patient
print(heart_rate.max(axis=0))

# Reading above threshold 80
print(heart_rate> 80)