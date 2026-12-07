from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HostEntry(SdkBaseModel):
    hostname: str
    """The hostname to use in the /etc/hosts entry."""

    ip_address: str = Field(alias="ipAddress")
    """The IP address to use in the /etc/hosts entry."""


class HostEntryDict(TypedDict):
    hostname: str
    ip_address: str
