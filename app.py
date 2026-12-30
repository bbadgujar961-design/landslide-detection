from flask import Flask, request, jsonify, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATABASE_PATH = os.path.join(BASE_DIR, "disaster_warning.db")

app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{DATABASE_PATH}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# --- DATABASE MODELS ---
class Location(db.Model):
    __tablename__ = "locations"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    lat = db.Column(db.Float, nullable=False)
    lng = db.Column(db.Float, nullable=False)
    current_risk_status = db.Column(db.String(20), nullable=False, default="Safe")
    alert_reason = db.Column(db.String(500), nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "lat": self.lat,
            "lng": self.lng,
            "current_risk_status": self.current_risk_status,
            "alert_reason": self.alert_reason
        }

class SensorLog(db.Model):
    __tablename__ = "sensor_logs"
    id = db.Column(db.Integer, primary_key=True)
    location_id = db.Column(db.Integer, db.ForeignKey("locations.id"), nullable=False)
    timestamp = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    rainfall_mm = db.Column(db.Float, nullable=False)
    soil_moisture_pct = db.Column(db.Float, nullable=False)
    tilt_deg = db.Column(db.Float, nullable=False)
    cloud_cover_pct = db.Column(db.Float, nullable=False)
    seismic_mag = db.Column(db.Float, nullable=False)

# --- RISK CALCULATION ENGINE ---
def calculate_risk(rainfall_mm, soil_moisture_pct, tilt_deg, cloud_cover_pct, seismic_mag):
    critical_reasons = []
    warning_reasons = []

    if rainfall_mm >= 100:
        critical_reasons.append(f"Heavy rainfall ({rainfall_mm} mm)")
    elif rainfall_mm >= 50:
        warning_reasons.append(f"Elevated rainfall ({rainfall_mm} mm)")

    if soil_moisture_pct >= 90:
        critical_reasons.append(f"Soil saturated ({soil_moisture_pct}%)")
    elif soil_moisture_pct >= 75:
        warning_reasons.append(f"High soil moisture ({soil_moisture_pct}%)")

    if tilt_deg >= 5:
        critical_reasons.append(f"Severe slope tilt ({tilt_deg}°)")
    elif tilt_deg >= 2:
        warning_reasons.append(f"Minor ground shift ({tilt_deg}°)")

    if seismic_mag >= 5:
        critical_reasons.append(f"Strong seismic shock (M{seismic_mag})")
    elif seismic_mag >= 3:
        warning_reasons.append(f"Micro-tremors detected (M{seismic_mag})")

    if cloud_cover_pct >= 90:
        warning_reasons.append("Heavy cloud cover (optical satellite obscured)")

    if critical_reasons or len(warning_reasons) >= 2:
        return "Critical", critical_reasons or warning_reasons
    elif warning_reasons:
        return "Warning", warning_reasons
    return "Safe", ["All parameters within normal baseline."]

# --- ROUTES ---
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/telemetry", methods=["POST"])
def receive_telemetry():
    data = request.get_json()
    if not data:
        return jsonify({"success": False, "error": "No JSON payload provided"}), 400

    location_id = int(data.get("location_id", 1))
    location = db.session.get(Location, location_id)
    if not location:
        return jsonify({"success": False, "error": f"Location ID {location_id} not found"}), 404

    rainfall_mm = float(data.get("rainfall_mm", 0))
    soil_moisture_pct = float(data.get("soil_moisture_pct", 0))
    tilt_deg = float(data.get("tilt_deg", 0))
    cloud_cover_pct = float(data.get("cloud_cover_pct", 0))
    seismic_mag = float(data.get("seismic_mag", 0))

    log = SensorLog(
        location_id=location_id,
        rainfall_mm=rainfall_mm,
        soil_moisture_pct=soil_moisture_pct,
        tilt_deg=tilt_deg,
        cloud_cover_pct=cloud_cover_pct,
        seismic_mag=seismic_mag
    )
    db.session.add(log)

    prev_status = location.current_risk_status
    risk_status, reasons = calculate_risk(rainfall_mm, soil_moisture_pct, tilt_deg, cloud_cover_pct, seismic_mag)

    location.current_risk_status = risk_status
    location.alert_reason = "; ".join(reasons)
    db.session.commit()

    if risk_status == "Critical" and prev_status != "Critical":
        print(f"🚨 [EMERGENCY ALERT TRIGGERED] {location.name}: {location.alert_reason}")

    return jsonify({"success": True, "location": location.to_dict()}), 201

@app.route("/api/status", methods=["GET"])
def get_status():
    locations = Location.query.all()
    return jsonify({
        "success": True,
        "count": len(locations),
        "locations": [loc.to_dict() for loc in locations]
    })

def initialize_database():
    with app.app_context():
        db.create_all()
        if Location.query.count() == 0:
            default_locations = [
                Location(name="East Khasi Hills, Meghalaya", lat=25.4670, lng=91.3662, current_risk_status="Safe", alert_reason="Normal baseline."),
                Location(name="Mangan District, Sikkim", lat=27.5330, lng=88.5122, current_risk_status="Safe", alert_reason="Normal baseline."),
                Location(name="Dima Hasao, Assam", lat=25.1764, lng=92.9376, current_risk_status="Safe", alert_reason="Normal baseline.")
            ]
            db.session.add_all(default_locations)
            db.session.commit()

if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=5000, debug=True)