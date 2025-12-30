import numpy as np

def fft_spectrum(signal, fs):
    n = len(signal)
    fft = np.fft.rfft(signal)
    freq = np.fft.rfftfreq(n, 1/fs)
    mag = abs(fft) / n
    return freq, mag

def peak_at(freq, mag, target, tol=1.0):
    idx = (freq > target - tol) & (freq < target + tol)
    return mag[idx].max() if idx.any() else 0.0
