import wfdb
import numpy as np

# Load record 200
record = wfdb.rdrecord('200')

# Extract ECG signal (channel 0)
ecg = record.p_signal[:, 0]

# Scale to integers (0–300 range for ESP32 demo)
scaled_ecg = np.interp(ecg, (ecg.min(), ecg.max()), (50, 250)).astype(int)

# Save to text file
with open("ecg_values.txt", "w") as f:
    f.write(",".join(map(str, scaled_ecg[:500])))  # save first 500 samples
print("✅ Abnormal ECG values saved to ecg_values.txt")
