from typing import TYPE_CHECKING, Any

from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .data import MqttRemoteConfigEntry


# https://developers.home-assistant.io/docs/integration_fetching_data#coordinated-single-api-poll-for-data-for-all-entities
class MqttRemoteDataUpdateCoordinator(DataUpdateCoordinator):
    config_entry: MqttRemoteConfigEntry

    async def _async_update_data(self) -> Any:
        """Update data via library."""
        pass
        try:
            # return await self.config_entry.runtime_data.client.async_get_data()
            return "{}"
        # except IntegrationBlueprintApiClientAuthenticationError as exception:
        #    raise ConfigEntryAuthFailed(exception) from exception
        # except IntegrationBlueprintApiClientError as exception:
        #    raise UpdateFailed(exception) from exception
        except Exception as exception:
            raise UpdateFailed(exception) from exception
        else:
            pass
