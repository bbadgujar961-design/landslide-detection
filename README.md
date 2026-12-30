# Landslide Detection & Early Warning System

IoT-based landslide monitoring and early warning system using sensor data simulation and real-time alerts.

## Features

- **Sensor Simulation**: Accelerometer, tilt sensor, and soil moisture monitoring
- **Real-time Dashboard**: Live sensor data visualization
- **Alert System**: Threshold-based early warning notifications
- **Data Logging**: SQLite database for historical sensor data
- **Web Interface**: Responsive dashboard for monitoring

## Tech Stack

- **Backend**: Python, Flask
- **Database**: SQLite
- **Frontend**: HTML, JavaScript, Chart.js
- **IoT Simulation**: Python sensor simulators

## Project Structure

```
landslide-detection/
├── app.py              # Flask web application
├── sensor_sim.py       # Sensor data simulator
├── templates/
│   └── index.html      # Dashboard template
├── requirements.txt    # Python dependencies
└── README.md
```

## Setup Instructions

### Prerequisites
- Python 3.8+
- pip package manager

### Installation

1. Clone the repository:
```bash
git clone https://github.com/bbadgujar961-design/landslide-detection.git
cd landslide-detection
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python app.py
```

4. Open browser and navigate to:
```
http://localhost:5000
```

## Usage

1. **Start Sensor Simulation**: The system automatically simulates sensor data
2. **Monitor Dashboard**: View real-time sensor readings
3. **Set Thresholds**: Configure alert thresholds for tilt, acceleration, moisture
4. **Receive Alerts**: Get notified when thresholds are exceeded

## Sensor Types

- **Accelerometer**: Detects ground vibrations
- **Tilt Sensor**: Monitors ground movement
- **Soil Moisture**: Tracks water content in soil
- **Rain Gauge**: Measures precipitation levels

## Alert Levels

- 🟢 **Normal**: All sensors within safe range
- 🟡 **Warning**: One or more sensors approaching threshold
- 🔴 **Critical**: Threshold exceeded, immediate action required

## Future Enhancements

- Integration with real IoT sensors (Arduino, Raspberry Pi)
- Machine learning for predictive analysis
- SMS/Email alert notifications
- Mobile app for field monitoring
- GIS integration for mapping sensor locations

## License

This project is part of Smart India Hackathon 2026.

## Author

**Bhavesh Badgujar** - AIML Student
