"""Sensor platform for La Meteo Agricole."""

from __future__ import annotations

from homeassistant.components.sensor import SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity, DataUpdateCoordinator

from .const import DOMAIN

PERCENTAGE = "%"

ALERT_TYPES = (
    "Vent violent",
    "Pluie-inondation",
    "Orages",
    "Inondation",
    "Neige-verglas",
    "Canicule",
    "Grand-froid",
    "Avalanches",
    "Vagues-submersion",
)

ALERT_LEVELS = {
    "Aucune alerte": 0,
    "Vert": 0,
    "Jaune": 1,
    "Orange": 2,
    "Rouge": 3,
}


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up La Meteo Agricole sensor entities."""
    coordinator: DataUpdateCoordinator = entry.runtime_data
    async_add_entities(
        [
            LaMeteoAgricoleAlertSensor(coordinator, entry),
            LaMeteoAgricoleMetricSensor(
                coordinator,
                entry,
                key="rain_chance",
                name="Rain chance",
                icon="mdi:weather-rainy",
                unit=PERCENTAGE,
            ),
            LaMeteoAgricoleMetricSensor(
                coordinator,
                entry,
                key="cloud_cover",
                name="Cloud cover",
                icon="mdi:weather-cloudy",
                unit=PERCENTAGE,
            ),
            LaMeteoAgricoleMetricSensor(
                coordinator,
                entry,
                key="uv",
                name="UV",
                icon="mdi:weather-sunny-alert",
            ),
        ]
    )


class LaMeteoAgricoleAlertSensor(CoordinatorEntity, SensorEntity):
    """Weather alert sensor compatible with Meteo France weather cards."""

    _attr_has_entity_name = True
    _attr_name = "Weather alert"

    def __init__(self, coordinator: DataUpdateCoordinator, entry: ConfigEntry) -> None:
        """Initialize the alert sensor."""
        super().__init__(coordinator)
        self._attr_unique_id = f"{entry.unique_id}_weather_alert"
        self._attr_device_info = {
            "identifiers": {(DOMAIN, entry.unique_id or entry.entry_id)},
            "manufacturer": "lameteoagricole.net",
            "name": entry.title,
        }
        self._attr_attribution = "Data provided by lameteoagricole.net"

    @property
    def native_value(self) -> str:
        """Return the highest active alert level."""
        if not self.coordinator.data.alerts:
            return "Aucune alerte"
        return _highest_level([alert.level for alert in self.coordinator.data.alerts])

    @property
    def extra_state_attributes(self) -> dict[str, object]:
        """Return alert attributes."""
        attributes: dict[str, object] = {alert_type: "Vert" for alert_type in ALERT_TYPES}

        active_alerts = []
        for alert in self.coordinator.data.alerts:
            attributes[alert.event] = alert.level
            active_alerts.append(
                {
                    "event": alert.event,
                    "level": alert.level,
                    "end": alert.end,
                    "label": alert.label,
                }
            )

        attributes["level"] = self.native_value
        attributes["alert_count"] = len(active_alerts)
        attributes["active_alerts"] = active_alerts
        return attributes


class LaMeteoAgricoleMetricSensor(CoordinatorEntity, SensorEntity):
    """Metric sensor compatible with Meteo France weather cards."""

    _attr_has_entity_name = True

    def __init__(
        self,
        coordinator: DataUpdateCoordinator,
        entry: ConfigEntry,
        *,
        key: str,
        name: str,
        icon: str,
        unit: str | None = None,
    ) -> None:
        """Initialize the metric sensor."""
        super().__init__(coordinator)
        self._key = key
        self._attr_name = name
        self._attr_icon = icon
        self._attr_native_unit_of_measurement = unit
        self._attr_unique_id = f"{entry.unique_id}_{key}"
        self._attr_device_info = {
            "identifiers": {(DOMAIN, entry.unique_id or entry.entry_id)},
            "manufacturer": "lameteoagricole.net",
            "name": entry.title,
        }
        self._attr_attribution = "Data provided by lameteoagricole.net"

    @property
    def native_value(self) -> int | float | None:
        """Return the current metric value."""
        data = self.coordinator.data
        current = data.current
        today = data.forecast[0] if data.forecast else None

        if self._key == "rain_chance":
            return _first_value(
                getattr(current, "precipitation_probability", None),
                getattr(today, "precipitation_probability", None),
            )
        if self._key == "cloud_cover":
            return _first_value(
                getattr(current, "cloud_coverage", None),
                getattr(today, "cloud_coverage", None),
            )
        if self._key == "uv":
            return _first_value(
                getattr(today, "uv_index", None),
                getattr(current, "uv_index", None),
            )
        return None


def _highest_level(levels: list[str]) -> str:
    """Return the highest alert level from Meteo France color labels."""
    highest = "Aucune alerte"
    for level in levels:
        if ALERT_LEVELS.get(level, 0) > ALERT_LEVELS[highest]:
            highest = level
    return highest


def _first_value(*values):
    """Return first non-empty value."""
    return next((value for value in values if value is not None), None)
