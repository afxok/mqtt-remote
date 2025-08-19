"""Adds config flow for MQTT Remote."""

from __future__ import annotations

import voluptuous as vol
from homeassistant import config_entries
from homeassistant.const import CONF_NAME
from homeassistant.helpers import selector
from slugify import slugify
from .const import DOMAIN, LOGGER


class MqttRemoteFlowHandler(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(
        self,
        user_input: dict | None = None,
    ) -> config_entries.ConfigFlowResult:
        _errors = {}
        if user_input is not None:
            try:
                pass
            except:
                pass
            else:
                await self.async_set_unique_id(unique_id=slugify(user_input["name"]))
                self._abort_if_unique_id_configured()
                return self.async_create_entry(
                    title=user_input[CONF_NAME],
                    data=user_input,
                )

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema(
                {
                    vol.Required("name", default=(user_input or {}).get("name", vol.UNDEFINED)): str,
                    vol.Required("topic", "zb-dongle/moes-ir-1"): str,
                },
            ),
            errors=_errors,
        )
