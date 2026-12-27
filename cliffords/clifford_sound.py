import numpy as np
import matplotlib.pyplot as plt
from scipy.io.wavfile import write
from scipy.signal import spectrogram
import os


# Clifford attractor
def clifford_att(x, y, a, b, c, d):
    x_n1 = np.sin(a * y) + c * np.cos(a * x)
    y_n1 = np.sin(b * x) + d * np.cos(b * y)
    return x_n1, y_n1


# Configuration
sample_rate = 44100
steps = 4410  # 0.1 second per parameter increment
increment = 0.01
max_value = 4.0

x0, y0 = 0.1, -0.1

min_freq = 150
max_freq = 2000

output_folder = "clifford_spectrograms"
os.makedirs(output_folder, exist_ok=True)

values = np.arange(0, max_value + increment / 2, increment)

audio_segments = []
phase = 0.0


# Generate audio for each parameter increment
for frame, value in enumerate(values):
    a = b = c = d = value

    xx = np.empty(steps)
    yy = np.empty(steps)

    xx[0], yy[0] = x0, y0

    # Generate attractor trajectory
    for i in range(steps - 1):
        xx[i + 1], yy[i + 1] = clifford_att(xx[i], yy[i], a, b, c, d)

    # Convert X into frequency
    frequency = min_freq + ((np.clip(xx, -2, 2) + 2) / 4) * (max_freq - min_freq)

    # Convert Y into amplitude
    amplitude = 0.5 * (1 + np.tanh(yy))

    # Generate continuous waveform
    phase_values = phase + np.cumsum(2 * np.pi * frequency / sample_rate)

    audio = amplitude * np.sin(phase_values)

    # Preserve phase between increments
    phase = phase_values[-1] % (2 * np.pi)

    # Fade segment edges to prevent clicking
    fade_length = int(sample_rate * 0.01)
    fade = np.linspace(0, 1, fade_length)

    audio[:fade_length] *= fade
    audio[-fade_length:] *= fade[::-1]

    audio_segments.append(audio)

    # Generate spectrogram for this increment
    frequencies, times, Sxx = spectrogram(
        audio, fs=sample_rate, nperseg=1024, noverlap=768
    )

    plt.figure(figsize=(8, 4))

    plt.pcolormesh(
        times, frequencies, 10 * np.log10(Sxx + 1e-12), shading="auto", cmap="magma"
    )

    plt.ylim(0, max_freq)
    plt.xlabel("Time (seconds)")
    plt.ylabel("Frequency (Hz)")
    plt.title(f"Clifford Spectrogram: {value:.2f}")
    plt.colorbar(label="Power (dB)")

    plt.tight_layout()

    plt.savefig(f"{output_folder}/spectrogram_{frame:03d}.png", dpi=150)

    plt.close()

    print(f"Generated increment {frame}: {value:.2f}")


# Compile all audio segments
final_audio = np.concatenate(audio_segments)

# Normalize audio
final_audio /= np.max(np.abs(final_audio)) + 1e-12

# Convert to 16-bit audio
final_audio = (final_audio * 32767).astype(np.int16)

# Export
write("clifford_sound.wav", sample_rate, final_audio)

print("Audio successfully generated.")
