from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExpressGatewayServiceNetworkConfiguration(SdkBaseModel):
    security_groups: Optional[list[str]] = Field(default=UNSET, alias="securityGroups")
    """The IDs of the security groups associated with the Express service."""

    subnets: Optional[list[str]] = UNSET
    """The IDs of the subnets associated with the Express service."""


class ExpressGatewayServiceNetworkConfigurationDict(TypedDict):
    security_groups: NotRequired[list[str]]
    subnets: NotRequired[list[str]]
