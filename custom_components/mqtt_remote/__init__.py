from __future__ import annotations

from datetime import timedelta
from typing import TYPE_CHECKING

from homeassistant.const import Platform
from homeassistant.core import HomeAssistant, callback
from homeassistant.setup import async_when_setup
from homeassistant.loader import async_get_loaded_integration
from homeassistant.components import mqtt
from homeassistant.util.json import json_loads
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.dispatcher import (
    async_dispatcher_connect,
    async_dispatcher_send,
)

from .const import DOMAIN, LOGGER
from .coordinator import MqttRemoteDataUpdateCoordinator
from .data import MqttRemoteData

from homeassistant.core import HomeAssistant
from .data import MqttRemoteConfigEntry

PLATFORMS: list[Platform] = [Platform.REMOTE]


# https://developers.home-assistant.io/docs/config_entries_index/#setting-up-an-entry
async def async_setup_entry(
    hass: HomeAssistant,
    entry: MqttRemoteConfigEntry,
) -> bool:
    """Set up this integration using UI."""
    coordinator = MqttRemoteDataUpdateCoordinator(
        hass=hass, logger=LOGGER, name=DOMAIN, update_interval=timedelta(hours=1)
    )
    entry.runtime_data = MqttRemoteData(
        integration=async_get_loaded_integration(hass, entry.domain),
        coordinator=coordinator,
    )

    # async_when_setup(hass, "mqtt", async_connect_mqtt)

    # https://developers.home-assistant.io/docs/integration_fetching_data#coordinated-single-api-poll-for-data-for-all-entities
    await coordinator.async_config_entry_first_refresh()

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    entry.async_on_unload(entry.add_update_listener(async_reload_entry))

    return True


async def async_unload_entry(
    hass: HomeAssistant,
    entry: MqttRemoteConfigEntry,
) -> bool:
    """Handle removal of an entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)


async def async_reload_entry(
    hass: HomeAssistant,
    entry: MqttRemoteConfigEntry,
) -> None:
    """Reload config entry."""
    await hass.config_entries.async_reload(entry.entry_id)


async def async_connect_mqtt(hass, component):
    context = hass.data[DOMAIN]["context"]

    @callback
    def async_handle_mqtt_message(msg):
        try:
            message = json_loads(msg.payload)
        except ValueError:
            # If invalid JSON
            # _LOGGER.error("Unable to parse payload as JSON: %s", msg.payload)
            return

        # message["topic"] = msg.topic
        # async_dispatcher_send(hass, DOMAIN, hass, context, message)

    # await mqtt.async_subscribe(hass, context.mqtt_topic, async_handle_mqtt_message, 1)

    return True
