from datetime import timedelta
import logging
import struct

from pymodbus.client import AsyncModbusTcpClient

from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import DOMAIN, SENSORS

_LOGGER = logging.getLogger(__name__)


def _decode_registers(registers: list[int], data_type: str, scale: float):
    raw = b"".join(struct.pack(">H", r) for r in registers)
    if data_type == "float32":
        return struct.unpack(">f", raw)[0] * scale
    if data_type == "int16":
        val = struct.unpack(">h", raw)[0]
        return val if scale == 1.0 else val * scale
    if data_type == "uint16":
        val = struct.unpack(">H", raw)[0]
        return val if scale == 1.0 else val * scale
    if data_type == "string":
        return raw.decode("ascii", errors="ignore").strip("\x00 ")
    return None


class ETAPProCoordinator(DataUpdateCoordinator):
    def __init__(
        self,
        hass: HomeAssistant,
        host: str,
        port: int,
        slave: int,
        scan_interval: int,
    ) -> None:
        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            update_interval=timedelta(seconds=scan_interval),
        )
        self.host = host
        self.port = port
        self.slave = slave
        self.client = AsyncModbusTcpClient(host=host, port=port, timeout=5)

    async def _async_update_data(self) -> dict:
        if not self.client.connected:
            connected = await self.client.connect()
            if not connected:
                raise UpdateFailed(f"Unable to connect to {self.host}:{self.port}")

        data = {}
        try:
            for key, _name, address, data_type, count, scale, *_rest in SENSORS:
                result = await self.client.read_holding_registers(
                    address=address,
                    count=count,
                    device_id=self.slave,
                )
                if result.isError():
                    _LOGGER.warning("Error reading register %s (%s)", address, key)
                    data[key] = None
                else:
                    data[key] = _decode_registers(result.registers, data_type, scale)
        except Exception as err:
            raise UpdateFailed(f"Modbus communication error: {err}") from err

        return data
