import numpy as np
from scipy.signal import hilbert
from .filters import bandpass

def envelope_rms(signal, fs):
    hf = bandpass(signal, fs, 500, fs/2 - 100)
    env = abs(hilbert(hf))
    return (env**2).mean() ** 0.5

