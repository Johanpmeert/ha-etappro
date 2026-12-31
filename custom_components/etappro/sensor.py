from homeassistant.components.sensor import SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN, MODE_STATUS_MAP, SENSORS
from .coordinator import ETAPProCoordinator


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: ETAPProCoordinator = hass.data[DOMAIN][entry.entry_id]
    entities = [
        ETAPProSensor(coordinator, entry.entry_id, spec) for spec in SENSORS
    ]
    entities.append(ETAPProStatusSensor(coordinator, entry.entry_id))
    async_add_entities(entities)


class ETAPProSensor(CoordinatorEntity, SensorEntity):
    _attr_has_entity_name = True

    def __init__(
        self, coordinator: ETAPProCoordinator, entry_id: str, spec: tuple
    ) -> None:
        super().__init__(coordinator)
        (
            self._key,
            name,
            _address,
            _data_type,
            _count,
            _scale,
            unit,
            device_class,
            state_class,
            precision,
        ) = spec

        self._attr_name = name
        self._attr_unique_id = f"{entry_id}_{self._key}"
        self._attr_native_unit_of_measurement = unit
        self._attr_device_class = device_class
        self._attr_state_class = state_class
        if precision is not None:
            self._attr_suggested_display_precision = precision

        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry_id)},
            name="ETAPPro EV Charger",
            manufacturer="ETAP",
            model="ETAPPro",
        )

    @property
    def native_value(self):
        return self.coordinator.data.get(self._key)


class ETAPProStatusSensor(CoordinatorEntity, SensorEntity):
    _attr_has_entity_name = True
    _attr_name = "Status"

    def __init__(self, coordinator: ETAPProCoordinator, entry_id: str) -> None:
        super().__init__(coordinator)
        self._attr_unique_id = f"{entry_id}_status"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry_id)},
            name="ETAPPro EV Charger",
            manufacturer="ETAP",
            model="ETAPPro",
        )

    def _clean_mode(self) -> str | None:
        raw = self.coordinator.data.get("mode")
        if raw is None:
            return None
        return raw.replace("\x00", "").strip()

    @property
    def native_value(self) -> str | None:
        mode = self._clean_mode()
        if mode is None:
            return None
        return MODE_STATUS_MAP.get(mode, f"Unknown ({mode})")

    @property
    def icon(self) -> str:
        mode = self._clean_mode()
        if mode in ("C2", "D2"):
            return "mdi:battery-charging"
        if mode in ("B1", "B2", "C1", "D1"):
            return "mdi:ev-plug-type2"
        if mode in ("E", "F"):
            return "mdi:alert-circle"
        return "mdi:ev-station"
