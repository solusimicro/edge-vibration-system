from .thresholds import THRESHOLDS

def classify(features):
    if features["acc_hf_rms_g"] > THRESHOLDS["acc_hf_rms_g"][1] \
       and features["kurtosis"] > THRESHOLDS["kurtosis"][1]:
        return 3, "BEARING_FAULT"

    if features["peak_2x_g"] > THRESHOLDS["peak_2x_g"][1]:
        return 2, "MISALIGNMENT"

    if features["peak_1x_g"] > THRESHOLDS["peak_1x_g"][1]:
        return 1, "UNBALANCE"

    return 0, "NORMAL"
