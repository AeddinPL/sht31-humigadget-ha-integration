"""Sensirion SHT31 Smart Gadget integration."""
from __future__ import annotations

import logging

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant

from .const import (
    CONF_BATTERY_INTERVAL,
    CONF_MAC,
    CONF_NAME,
    CONF_SCAN_INTERVAL,
    DEFAULT_BATTERY_INTERVAL,
    DEFAULT_SCAN_INTERVAL,
    DOMAIN,
)
from .coordinator import SHT31Coordinator

_LOGGER = logging.getLogger(__name__)

PLATFORMS: list[Platform] = [Platform.SENSOR]


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up Sensirion SHT31 Smart Gadget from a config entry."""
    hass.data.setdefault(DOMAIN, {})

    mac = entry.data[CONF_MAC]
    name = entry.data.get(CONF_NAME, "SHT31")
    scan_interval = entry.options.get(CONF_SCAN_INTERVAL, DEFAULT_SCAN_INTERVAL)
    battery_interval = entry.options.get(
        CONF_BATTERY_INTERVAL, DEFAULT_BATTERY_INTERVAL
    )

    coordinator = SHT31Coordinator(
        hass,
        address=mac,
        name=name,
        scan_interval=scan_interval,
        battery_interval=battery_interval,
    )

    # Reload the entry when the user changes the polling options in the UI.
    entry.async_on_unload(entry.add_update_listener(_async_update_listener))

    # Perform initial data fetch
    await coordinator.async_config_entry_first_refresh()

    hass.data[DOMAIN][entry.entry_id] = coordinator

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def _async_update_listener(hass: HomeAssistant, entry: ConfigEntry) -> None:
    """Reload the entry after its options change."""
    await hass.config_entries.async_reload(entry.entry_id)


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload a config entry."""
    unload_ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if unload_ok:
        hass.data[DOMAIN].pop(entry.entry_id)

    return unload_ok
