from typing import TYPE_CHECKING


from dataclasses import dataclass

if TYPE_CHECKING:
    from homeassistant.config_entries import ConfigEntry

from homeassistant.loader import Integration
from .coordinator import MqttRemoteDataUpdateCoordinator


type MqttRemoteConfigEntry = ConfigEntry[MqttRemoteData]


@dataclass
class MqttRemoteData:
    coordinator: MqttRemoteDataUpdateCoordinator
    integration: Integration
