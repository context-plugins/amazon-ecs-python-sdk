from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_proxy_configuration import TypeProxyConfigurationOrStr
from .key_value_pair import KeyValuePair, KeyValuePairDict


class ProxyConfiguration(SdkBaseModel):
    type_: Optional[TypeProxyConfigurationOrStr] = Field(default=UNSET, alias="type")
    """The proxy type. The only supported value is APPMESH."""

    container_name: str = Field(alias="containerName")
    """The name of the container that will serve as the App Mesh proxy."""

    properties: Optional[list[KeyValuePair]] = UNSET
    """The set of network configuration parameters to provide the Container Network Interface (CNI) plugin, specified as
    key-value pairs. IgnoredUID - (Required) The user ID (UID) of the proxy container as defined by the user parameter
    in a container definition. This is used to ensure the proxy ignores its own traffic. If IgnoredGID is specified,
    this field can be empty. IgnoredGID - (Required) The group ID (GID) of the proxy container as defined by the user
    parameter in a container definition. This is used to ensure the proxy ignores its own traffic. If IgnoredUID is
    specified, this field can be emp"""


class ProxyConfigurationDict(TypedDict):
    type_: NotRequired[TypeProxyConfigurationOrStr]
    container_name: str
    properties: NotRequired[list[KeyValuePairDict]]
