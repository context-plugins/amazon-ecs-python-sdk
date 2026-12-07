from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkInterface(SdkBaseModel):
    attachment_id: Optional[str] = Field(default=UNSET, alias="attachmentId")
    """The attachment ID for the network interface."""

    private_ipv4_address: Optional[str] = Field(default=UNSET, alias="privateIpv4Address")
    """The private IPv4 address for the network interface."""

    ipv6_address: Optional[str] = Field(default=UNSET, alias="ipv6Address")
    """The private IPv6 address for the network interface."""


class NetworkInterfaceDict(TypedDict):
    attachment_id: NotRequired[str]
    private_ipv4_address: NotRequired[str]
    ipv6_address: NotRequired[str]
