import requests
import time
import random

URL = "http://127.0.0.1:5000/api/telemetry"

STATIONS = [
    {"id": 1, "name": "East Khasi Hills, Meghalaya"},
    {"id": 2, "name": "Mangan District, Sikkim"},
    {"id": 3, "name": "Dima Hasao, Assam"}
]

def generate_telemetry(station_id):
    roll = random.random()
    is_seismic = roll < 0.08      # 8% chance of high-altitude rock detachment
    is_storm = roll > 0.85        # 15% chance of severe cloudburst

    if is_seismic:
        event = "SEISMIC DETACHMENT"
        payload = {
            "location_id": station_id,
            "rainfall_mm": round(random.uniform(5.0, 20.0), 1),
            "soil_moisture_pct": round(random.uniform(40.0, 60.0), 1),
            "tilt_deg": round(random.uniform(6.0, 14.0), 2),
            "cloud_cover_pct": round(random.uniform(20.0, 60.0), 1),
            "seismic_mag": round(random.uniform(5.1, 6.3), 1)
        }
    elif is_storm:
        event = "MONSOON CLOUDBURST"
        payload = {
            "location_id": station_id,
            "rainfall_mm": round(random.uniform(110.0, 175.0), 1),
            "soil_moisture_pct": round(random.uniform(91.0, 99.0), 1),
            "tilt_deg": round(random.uniform(2.5, 5.2), 2),
            "cloud_cover_pct": 100.0,
            "seismic_mag": round(random.uniform(0.5, 1.2), 1)
        }
    else:
        event = "BASELINE"
        payload = {
            "location_id": station_id,
            "rainfall_mm": round(random.uniform(0.0, 15.0), 1),
            "soil_moisture_pct": round(random.uniform(25.0, 50.0), 1),
            "tilt_deg": round(random.uniform(0.0, 0.8), 2),
            "cloud_cover_pct": round(random.uniform(10.0, 45.0), 1),
            "seismic_mag": round(random.uniform(0.0, 1.0), 1)
        }

    return payload, event

def main():
    print("📡 Virtual IoT network started...")
    print("Press Ctrl+C to exit.\n")
    while True:
        for st in STATIONS:
            payload, event = generate_telemetry(st["id"])
            current_time = time.strftime('%H:%M:%S')
            try:
                res = requests.post(URL, json=payload, timeout=2)
                status = res.json().get("location", {}).get("current_risk_status", "Err")
                print(f"[{current_time}] {st['name']} | {event:<20} -> Status: {status}")
            except requests.exceptions.ConnectionError:
                print(f"[{current_time}] ❌ Connection failed. Check if app.py is running.")
            except Exception as e:
                print(f"[{current_time}] ❌ Error: {e}")
            time.sleep(1)
        time.sleep(1.5)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n🛑 Stopped.")