from diagnostics.health_index import health_index
from diagnostics.fault_classifier import classify

def process(features):
    hi = health_index(features)
    code, label = classify(features)

    return {
        "health_index": round(hi, 3),
        "fault_code": code,
        "fault_label": label,
        "features": features
    }
