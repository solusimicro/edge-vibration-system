# FastAPI service
from fastapi import FastAPI, HTTPException
from api.models import SignalInput
from config.assets import ASSETS
from feature_extract.features import extract_features
from engine.processor import process
from communication.mqtt_client import send

app = FastAPI(title="Edge Vibration Service")

@app.post("/process")
def process_signal(data: SignalInput):

    if data.asset_id not in ASSETS:
        raise HTTPException(status_code=404, detail="Asset not found")

    cfg = ASSETS[data.asset_id]

    try:
        features = extract_features(
            data.signal,
            cfg["fs"],
            cfg["rpm"]
        )

        result = process(features)
        result["asset_id"] = data.asset_id

        try:
            send(f"vibration/{data.asset_id}", result)
        except Exception as e:
            result["mqtt_error"] = str(e)

        return result

    except Exception as e:
        # INI AKAN KELUAR SEBAGAI JSON
        raise HTTPException(status_code=500, detail=str(e))
