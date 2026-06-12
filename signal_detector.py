import numpy as np
import matplotlib.pyplot as plt
from numpy.fft import fft

# ====================================
# SETTINGS
# ====================================

sample_rate = 1000      # samples per second
duration = 1            # seconds

# ====================================
# USER INPUT
# ====================================

freq1 = float(input("Enter Frequency 1 (Hz): "))
freq2 = float(input("Enter Frequency 2 (Hz): "))
freq3 = float(input("Enter Frequency 3 (Hz): "))

noise_level = float(input("Enter Noise Level (0.1 - 3): "))

# ====================================
# TIME VECTOR
# ====================================

t = np.linspace(0, duration, sample_rate)

# ====================================
# CREATE SIGNALS
# ====================================

signal1 = np.sin(2 * np.pi * freq1 * t)
signal2 = np.sin(2 * np.pi * freq2 * t)
signal3 = np.sin(2 * np.pi * freq3 * t)

signal = signal1 + signal2 + signal3

# ====================================
# ADD NOISE
# ====================================

noise = np.random.normal(0, noise_level, len(t))

received_signal = signal + noise

# ====================================
# FFT ANALYSIS
# ====================================

fft_result = fft(received_signal)

fft_magnitude = np.abs(fft_result)

frequencies = np.fft.fftfreq(
    len(t),
    d=1/sample_rate
)

# ====================================
# POSITIVE FREQUENCIES ONLY
# ====================================

positive = frequencies >= 0

positive_freqs = frequencies[positive]

positive_magnitudes = fft_magnitude[positive]

# ====================================
# PEAK DETECTION
# ====================================

threshold = np.max(positive_magnitudes) * 0.30

detected = []

for i in range(len(positive_magnitudes)):

    if positive_magnitudes[i] > threshold:

        detected.append(
            positive_freqs[i]
        )

# ====================================
# REMOVE DUPLICATES
# ====================================

unique_frequencies = []

for freq in detected:

    if len(unique_frequencies) == 0:

        unique_frequencies.append(freq)

    elif abs(freq - unique_frequencies[-1]) > 1:

        unique_frequencies.append(freq)

# ====================================
# RESULTS
# ====================================

print("\nDetected Frequencies:")

for freq in unique_frequencies:

    index = np.argmin(
        np.abs(positive_freqs - freq)
    )

    strength = positive_magnitudes[index]

    print(
        f"{freq:.2f} Hz  "
        f"Magnitude = {strength:.2f}"
    )

# ====================================
# TIME DOMAIN PLOT
# ====================================

plt.figure(figsize=(10,4))

plt.plot(t, received_signal)

plt.title("Received Signal")

plt.xlabel("Time (seconds)")

plt.ylabel("Amplitude")

plt.grid()

plt.show()

# ====================================
# FREQUENCY DOMAIN PLOT
# ====================================

plt.figure(figsize=(10,4))

plt.plot(
    positive_freqs,
    positive_magnitudes
)

for freq in unique_frequencies:

    plt.axvline(
        freq,
        linestyle="--"
    )

plt.title("FFT Spectrum")

plt.xlabel("Frequency (Hz)")

plt.ylabel("Magnitude")

plt.grid()

plt.show()