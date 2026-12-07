from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkInterfaceCountRequest(SdkBaseModel):
    min: Optional[int] = UNSET
    """The minimum number of network interfaces. Instance types that support fewer network interfaces are excluded from
    selection."""

    max: Optional[int] = UNSET
    """The maximum number of network interfaces. Instance types that support more network interfaces are excluded from
    selection."""


class NetworkInterfaceCountRequestDict(TypedDict):
    min: NotRequired[int]
    max: NotRequired[int]
