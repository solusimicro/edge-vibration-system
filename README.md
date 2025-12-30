# Edge Vibration System

Industrial edge vibration monitoring system using Python, FastAPI, MQTT, and TeslaSCADA.

## Architecture

Sensor → Edge Device → Feature Extraction → Health Index → MQTT → SCADA

## Features

- RMS, Peak, Kurtosis
- LF / MF / HF band energy
- Health Index
- Fault classification
- MQTT publish
- TeslaSCADA ready

## Project Structure

api/ FastAPI service
feature_extract/ Vibration feature extraction
engine/ Health & fault logic
communication/ MQTT client
config/ Asset configuration
test_simulation.py Signal simulation
systemd/ Linux service

## Run (Development)

'''bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m uvicorn api.app:app --reload

### Project Flow

Signal (simulasi / sensor)
↓
FastAPI Edge Service
↓
Feature Extraction (RMS, Peak, Kurtosis, dst)
↓
Health Index & Fault Logic
↓
MQTT Publish
↓
TeslaSCADA (Tag + Alarm + Trend)
