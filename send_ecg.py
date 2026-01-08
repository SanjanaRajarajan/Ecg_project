import serial
import time

# Adjust to your ESP32 COM port (check in Device Manager)
SERIAL_PORT = 'COM5'   # <-- change if needed
BAUD_RATE = 115200

# Open serial connection
ser = serial.Serial(SERIAL_PORT, BAUD_RATE)
time.sleep(2)  # wait for ESP32 reset

# Load ECG values from text file
with open("ecg_values.txt", "r") as f:
    ecg_values = [int(line.strip()) for line in f if line.strip().isdigit()]

print(f"✅ Loaded {len(ecg_values)} ECG values. Sending to ESP32...")

# Send ECG values one by one
for val in ecg_values:
    ser.write(f"{val}\n".encode())   # send as text line
    print(f"Sent: {val}")
    time.sleep(0.5)  # small delay to simulate real-time streaming

ser.close()
print("✅ Finished sending ECG data.")
