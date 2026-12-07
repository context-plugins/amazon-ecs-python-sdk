from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .host_shared_alb_configuration import HostSharedAlbConfiguration, HostSharedAlbConfigurationDict


class GatewayConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    host_shared_alb: Optional[HostSharedAlbConfiguration] = Field(default=UNSET, alias="hostSharedAlb")


class GatewayConfigurationDict(TypedDict):
    host_shared_alb: NotRequired[HostSharedAlbConfigurationDict]
