from homeassistant.components.sensor import SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN, SENSORS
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
