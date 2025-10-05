import matplotlib.pyplot as plt
import numpy as np

def plot_frequency_response(freqs, v_out, f0_target=None):
    """
    Plotting utilities for bandpass filter.
    """
    magnitude_db = 20 * np.log10(v_out)
    plt.figure(figsize=(10, 6))
    plt.semilogx(freqs, magnitude_db, label='Output Voltage')
    if f0_target:
        plt.axvline(f0_target, color='r', linestyle='--', label='Target f0')
    plt.title('Bandpass Filter Frequency Response')
    plt.xlabel('Frequency [Hz]')
    plt.ylabel('Magnitude [dB]')
    plt.grid(True, which='both', linestyle='--', linewidth=0.5)
    plt.legend()
    plt.show()