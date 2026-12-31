# ETAPPro EV Charger for Home Assistant

A local-polling Home Assistant custom integration for **ETAPPro EV chargers** via Modbus TCP. It provides 21 sensors—including power, voltage, current, temperatures, energy counter, and a human-readable **Status** sensor with dynamic icons—configured directly through the Home Assistant UI (no YAML editing required).

## Requirements

* **Home Assistant** `2026.12` or newer
* **ETAPPro EV charger** reachable on your local network with Modbus TCP enabled (default port `502`, slave ID `1`)
* *(Recommended)* **HACS** (Home Assistant Community Store) for easy installation and updates

---

## Installation

### Option 1: Install via HACS (Recommended)

1. Open Home Assistant and go to **HACS** in the sidebar.
2. Click the three-dot menu (**⋮**) in the top-right corner and select **Custom repositories**.
3. Paste the repository URL into the **Repository** field: https://github.com/Johanpmeert/ha-etappro
4. Set **Type** to **Integration** and click **Add**.
5. Close the dialog, search for **ETAPPro EV Charger** in HACS, and open it.
6. Click **Download** in the bottom-right corner and confirm.
7. **Restart Home Assistant** (**Settings** → **System** → **Restart** → **Restart Home Assistant**).

### Option 2: Manual Installation

1. Go to `https://github.com/Johanpmeert/ha-etappro`, click the green **`<> Code`** button, and select **Download ZIP**.
2. Extract the ZIP file on your computer.
3. Copy the `custom_components/etappro` folder into your Home Assistant configuration directory so the path looks like:
/config/custom_components/etappro/
