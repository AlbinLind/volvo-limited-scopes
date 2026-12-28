"""Constants for the Volvo integration."""

from homeassistant.const import Platform
from homeassistant.util.hass_dict import HassKey

DOMAIN = "volvo_limited"

# Limited scopes - excludes sensitive commands
LIMITED_SCOPES = [
    "openid",
    "conve:battery_charge_level",
    "conve:brake_status",
    "conve:climatization_start_stop",
    "conve:command_accessibility",
    "conve:commands",
    "conve:diagnostics_engine_status",
    "conve:diagnostics_workshop",
    "conve:doors_status",
    "conve:engine_status",
    "conve:fuel_status",
    "conve:lock_status",
    "conve:odometer_status",
    "conve:trip_statistics",
    "conve:tyre_status",
    "conve:vehicle_relation",
    "conve:warnings",
    "conve:windows_status",
    "energy:capability:read",
    "energy:state:read",
    "location:read",
]
# Excluded sensitive scopes:
# - conve:lock (lock car)
# - conve:unlock (unlock car)
# - conve:engine_start_stop (start/stop engine)
# - conve:honk_flash (honk and flash)

PLATFORMS: list[Platform] = [
    Platform.BINARY_SENSOR,
    Platform.BUTTON,
    Platform.DEVICE_TRACKER,
    Platform.LOCK,
    Platform.SENSOR,
]

API_NONE_VALUE = "UNSPECIFIED"
CONF_VIN = "vin"
DATA_BATTERY_CAPACITY = "battery_capacity_kwh"
MANUFACTURER = "Volvo"
VOLVO_DEV_PORTAL_URL = "https://developer.volvocars.com/account/#your-api-applications"

# Per entry, the forbidden refresh token and when it was first forbidden.
# Kept in hass.data so it survives setup retries.
DATA_REFRESH_FORBIDDEN: HassKey[dict[str, tuple[str, float]]] = HassKey(
    f"{DOMAIN}_refresh_forbidden"
)
