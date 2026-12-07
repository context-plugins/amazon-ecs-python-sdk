from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .update_gateway_alb_configuration import UpdateGatewayAlbConfiguration, UpdateGatewayAlbConfigurationDict


class UpdateGatewayConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    host_shared_alb: Optional[UpdateGatewayAlbConfiguration] = Field(default=UNSET, alias="hostSharedAlb")


class UpdateGatewayConfigurationDict(TypedDict):
    host_shared_alb: NotRequired[UpdateGatewayAlbConfigurationDict]
