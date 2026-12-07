from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateGatewayNetworkConfiguration(SdkBaseModel):
    inbound_security_group: Optional[str] = Field(default=UNSET, alias="inboundSecurityGroup")
    """The ID of a security group that you provide to control inbound traffic to the load balancers that the gateway
    manages. When you specify a security group, the gateway doesn't create inbound rules on the security group it
    manages."""


class UpdateGatewayNetworkConfigurationDict(TypedDict):
    inbound_security_group: NotRequired[str]
