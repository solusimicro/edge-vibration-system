import numpy as np
from scipy.stats import kurtosis
from signal_processing.filters import bandpass
from signal_processing.spectrum import fft_spectrum, peak_at
from signal_processing.envelope import envelope_rms

def rms(x):
    x = np.asarray(x)
    return (x**2).mean() ** 0.5

def extract_features(signal, fs, rpm):
    signal = np.asarray(signal)
    vel = np.cumsum(signal) / fs

    lf = bandpass(signal, fs, 5, 50)
    mf = bandpass(signal, fs, 50, 300)
    hf = bandpass(signal, fs, 300, fs/2 - 10)

    freq, mag = fft_spectrum(signal, fs)
    f1x = rpm / 60

    return {
        "overall_vel_rms_g": rms(vel),
        "overall_acc_rms_g": rms(signal),
        "overall_acc_peak_g": max(abs(signal)),
        "acc_lf_rms_g": rms(lf),
        "acc_mf_rms_g": rms(mf),
        "acc_hf_rms_g": rms(hf),
        "kurtosis": kurtosis(signal, fisher=False),
        "peak_1x_g": peak_at(freq, mag, f1x),
        "peak_2x_g": peak_at(freq, mag, 2*f1x),
        "peak_3x_g": peak_at(freq, mag, 3*f1x),
        "envelope_rms": envelope_rms(signal, fs)
    }
