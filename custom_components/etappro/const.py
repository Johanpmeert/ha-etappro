DOMAIN = "etappro"

DEFAULT_PORT = 502
DEFAULT_SLAVE = 1
DEFAULT_SCAN_INTERVAL = 10

CONF_SLAVE = "slave"

# Each entry maps directly to your YAML sensors:
# (key, name, address, data_type, count, scale, unit, device_class, state_class, precision)
SENSORS = [
    ("mode", "Mode", 1201, "string", 5, 1.0, None, None, None, None),
    ("availability", "Availability", 1200, "int16", 1, 1.0, None, None, None, None),
    ("max_current", "Max Current", 1100, "float32", 2, 0.001, "A", "current", "measurement", 1),
    ("applied_max_current", "Applied Max Current", 1206, "float32", 2, 1.0, "A", "current", "measurement", 1),
    ("current_setpoint", "Current Setpoint", 1210, "float32", 2, 1.0, "A", "current", "measurement", 1),
    ("setpoint_status", "Setpoint Status", 1214, "uint16", 1, 1.0, None, None, None, None),
    ("charging_phases", "Charging Phases", 1215, "uint16", 1, 1.0, None, None, None, None),
    ("board_temp", "Board Temperature", 1102, "float32", 2, 1.0, "°C", "temperature", "measurement", 1),
    ("ev_plug_temp", "EV Plug Temperature", 1106, "float32", 2, 1.0, "°C", "temperature", "measurement", 1),
    ("grid_plug_temp", "Grid Plug Temperature", 1108, "float32", 2, 1.0, "°C", "temperature", "measurement", 1),
    ("voltage_l1", "Voltage L1", 306, "float32", 2, 1.0, "V", "voltage", "measurement", 1),
    ("voltage_l2", "Voltage L2", 308, "float32", 2, 1.0, "V", "voltage", "measurement", 1),
    ("voltage_l3", "Voltage L3", 310, "float32", 2, 1.0, "V", "voltage", "measurement", 1),
    ("current_l1", "Current L1", 320, "float32", 2, 1.0, "A", "current", "measurement", 1),
    ("current_l2", "Current L2", 322, "float32", 2, 1.0, "A", "current", "measurement", 1),
    ("current_l3", "Current L3", 324, "float32", 2, 1.0, "A", "current", "measurement", 1),
    ("power_l1", "Active Power L1", 338, "float32", 2, 1.0, "W", "power", "measurement", 0),
    ("power_l2", "Active Power L2", 340, "float32", 2, 1.0, "W", "power", "measurement", 0),
    ("power_l3", "Active Power L3", 342, "float32", 2, 1.0, "W", "power", "measurement", 0),
    ("power_total", "Active Power Total", 344, "float32", 2, 1.0, "W", "power", "measurement", 0),
    ("energy_counter", "Energy Counter", 374, "float32", 2, 1.0, "Wh", "energy", "total_increasing", 0),
]
MODE_STATUS_MAP = {
    "A1": "Unplugged",
    "A2": "Unplugged (Ready)",
    "B1": "Connected (Waiting)",
    "B2": "Connected (Ready)",
    "C1": "Charging Requested",
    "C2": "Charging",
    "D1": "Charging (Ventilation Req.)",
    "D2": "Charging (Ventilated)",
    "E": "No Power / Offline",
    "F": "Charger Fault",
}
```[cite: 3]

### 2. Add the status sensor to `custom_components/etappro/sensor.py`
Update your `sensor.py` to import `MODE_STATUS_MAP`, append `ETAPProStatusSensor` to the `entities` list, and define the class at the bottom:

```python
from .const import DOMAIN, MODE_STATUS_MAP, SENSORS
