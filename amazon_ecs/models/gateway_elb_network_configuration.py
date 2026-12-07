from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ip_address_type import IpAddressTypeOrStr


class GatewayElbNetworkConfiguration(SdkBaseModel):
    inbound_security_group: Optional[str] = Field(default=UNSET, alias="inboundSecurityGroup")
    """The ID of a security group that you provide to control inbound traffic to the load balancers that the gateway
    manages. When you specify a security group, the gateway doesn't create inbound rules on the security group it
    manages."""

    subnets: Optional[list[str]] = UNSET
    """The subnets for the load balancers that the gateway manages. The default is the subnets in the default VPC."""

    ip_address_type: Optional[IpAddressTypeOrStr] = Field(default=UNSET, alias="ipAddressType")
    """The IP address type for the load balancers that the gateway manages. The default is dualstack."""


class GatewayElbNetworkConfigurationDict(TypedDict):
    inbound_security_group: NotRequired[str]
    subnets: NotRequired[list[str]]
    ip_address_type: NotRequired[IpAddressTypeOrStr]
