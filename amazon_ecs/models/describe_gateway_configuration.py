from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .describe_gateway_alb_configuration import DescribeGatewayAlbConfiguration, DescribeGatewayAlbConfigurationDict


class DescribeGatewayConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    host_shared_alb: Optional[DescribeGatewayAlbConfiguration] = Field(default=UNSET, alias="hostSharedAlb")


class DescribeGatewayConfigurationDict(TypedDict):
    host_shared_alb: NotRequired[DescribeGatewayAlbConfigurationDict]
