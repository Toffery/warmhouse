from datetime import datetime, timezone
import os
import random

from fastapi import FastAPI
import uvicorn


LOCATION_SENSOR_MAP = {
    '1': 'Living Room',
    '2': 'Bedroom',
    '3': 'Kitchen',
}

SENSOR_LOCATION_MAP = {
    'Living Room': '1',
    'Bedroom': '2',
    'Kitchen': '3',
}

app = FastAPI(title='Temperature API')

@app.get("/")
async def root():
    return {"message": "Welcome to the Temperature API"}

@app.get('/temperature')
@app.get('/temperature/{sensor_id}')
async def get_temperature_by_location(location: str | None = None, sensor_id: str | None = None):
    if location is None:
        location = LOCATION_SENSOR_MAP.get(sensor_id, 'Unknown')

    if sensor_id is None:
        sensor_id = SENSOR_LOCATION_MAP.get(location, '0')

    return {
        "value": round(random.uniform(18, 26), 1),
        "unit": "°C",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "location": location,
        "sensor_id": sensor_id,
        "status": "active",
        "sensor_type": "temperature",
        "description": f"Temperature in {location}",
    }


if __name__ == '__main__':
    port = int(os.getenv('PORT', 8081))
    uvicorn.run('main:app', host='0.0.0.0', port=port)
