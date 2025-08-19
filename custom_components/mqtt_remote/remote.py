from __future__ import annotations

from collections.abc import Iterable
from typing import TYPE_CHECKING, Any

from homeassistant.components.remote import RemoteEntity, RemoteEntityDescription

from .entity import MqttRemoteEntity

from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .coordinator import MqttRemoteDataUpdateCoordinator
from .data import MqttRemoteConfigEntry

ENTITY_DESCRIPTIONS = (
    RemoteEntityDescription(
        key="mqtt_remote",
        name="Integration Remote",
        icon="mdi:format-quote-close",
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: MqttRemoteConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the remote platform."""
    async_add_entities(
        MqttRemoteRemote(
            coordinator=entry.runtime_data.coordinator,
            entity_description=entity_description,
        )
        for entity_description in ENTITY_DESCRIPTIONS
    )


class MqttRemoteRemote(MqttRemoteEntity, RemoteEntity):
    def __init__(
        self,
        coordinator: MqttRemoteDataUpdateCoordinator,
        entity_description: RemoteEntityDescription,
    ) -> None:
        """Initialize the remote class."""
        super().__init__(coordinator)
        self.entity_description = entity_description

    async def async_send_command(self, command: Iterable[str], **kwargs: Any) -> None:
        # await self.coordinator.config_entry.runtime_data.client.async_set_title("bar")
        # await self.coordinator.async_request_refresh()
        pass

    async def async_learn_command(self, command: Iterable[str], **kwargs: Any) -> None:
        # await self.coordinator.config_entry.runtime_data.client.async_set_title("foo")
        # await self.coordinator.async_request_refresh()
        pass
