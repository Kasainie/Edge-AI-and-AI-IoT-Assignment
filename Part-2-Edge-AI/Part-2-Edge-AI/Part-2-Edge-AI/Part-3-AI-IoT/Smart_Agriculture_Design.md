# AI-Driven IoT System for Smart Agriculture

## Sensors Used

| Sensor | Function |
|-------|---------|
| Soil Moisture | Measures soil water content |
| Temperature | Measures air temperature |
| Humidity | Measures air moisture |
| Light Sensor | Measures sunlight exposure |
| pH Sensor | Measures soil acidity |
| Rain Sensor | Detects rainfall |

## AI Model

Model Type: LSTM Neural Network

Inputs:
- Temperature
- Humidity
- Soil moisture
- Sunlight
- pH
- Rainfall

Outputs:
- Crop yield prediction
- Water need estimation
- Fertilizer recommendation

Example architecture:

Input → LSTM (64) → LSTM (32) → Dense (1)

## Data Flow Diagram

(Sensors)
     ↓
Microcontroller (RASPBERRY PI/ARDUINO)
     ↓
Data Preprocessing
     ↓
AI Prediction Model
     ↓
Dashboard/Mobile App
     ↓
Automatic Irrigation System
