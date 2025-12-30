import numpy as np
import requests

URL = "http://localhost:8000/process"

ASSET_ID = "PUMP_01_DE"
FS = 5000
RPM = 1500
DURATION = 1.0

t = np.linspace(0, DURATION, int(FS * DURATION), endpoint=False)

signal = (
    0.15 * np.sin(2 * np.pi * (RPM / 60) * t) +
    0.05 * np.random.randn(len(t))
)

payload = {
    "asset_id": ASSET_ID,
    "signal": signal.tolist()
}

# ===============================
# REQUEST (INI HARUS ADA DULU)
# ===============================
response = requests.post(URL, json=payload)

# ===============================
# DEBUG OUTPUT (SETELAH RESPON
