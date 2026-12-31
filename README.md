# ETAPPro EV Charger for Home Assistant

A local-polling Home Assistant custom integration for **ETAPPro EV chargers** via Modbus TCP. It provides 21 sensors—including power, voltage, current, temperatures, energy counter, and a human-readable **Status** sensor with dynamic icons—configured directly through the Home Assistant UI (no YAML editing required).

## Requirements

* **Home Assistant** `2026.12` or newer
* **ETAPPro EV charger** reachable on your local network with Modbus TCP enabled (default port `502`, slave ID `1`)
* A **GitHub account** (if installing via the built-in Marketplace)

---

## Installation

### Option 1: Install via Home Assistant Marketplace (Recommended)

1. Open Home Assistant and go to **Settings** → **Marketplace**.
2. Click **Add from link**.
3. Paste the repository URL: https://github.com/Johanpmeert/ha-etappro
4. If prompted, sign in with your GitHub account via the device authorization screen.
5. Download/install **ETAPPro EV Charger**.
6. Stay in **Settings** → **Marketplace**, search for **ETAPPro EV Charger**, and open it.
7. Click the blue **Install** button on the right-hand side and confirm. (Wait until it shows the installed version before continuing.)
8. Fill in the ETAPPro ip address, rest should be ok.
9. **Restart Home Assistant** (**Settings** → **System** → **Restart** → **Restart Home Assistant**).

### Option 2: Manual Installation

1. Go to `https://github.com/Johanpmeert/ha-etappro`, click the green **`<> Code`** button, and select **Download ZIP**.
2. Extract the ZIP file on your computer.
3. Copy the `custom_components/etappro` folder into your Home Assistant configuration directory so the path looks like:
/config/custom_components/etappro/
