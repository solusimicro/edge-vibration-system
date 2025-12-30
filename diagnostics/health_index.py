from .thresholds import THRESHOLDS

WEIGHTS = {
    "acc_hf_rms_g": 0.4,
    "kurtosis": 0.3,
    "peak_1x_g": 0.3
}

def normalize(v, w, a):
    return min(1, max(0, (v - w)/(a - w)))

def health_index(features):
    score = 0
    for k, wgt in WEIGHTS.items():
        w, a = THRESHOLDS[k]
        score += wgt * normalize(features[k], w, a)
    return max(0, 1 - score)
