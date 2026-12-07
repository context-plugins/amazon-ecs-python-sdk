from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkBandwidthGbpsRequest(SdkBaseModel):
    min: Optional[float] = UNSET
    """The minimum network bandwidth in Gbps. Instance types with lower network bandwidth are excluded from
    selection."""

    max: Optional[float] = UNSET
    """The maximum network bandwidth in Gbps. Instance types with higher network bandwidth are excluded from
    selection."""


class NetworkBandwidthGbpsRequestDict(TypedDict):
    min: NotRequired[float]
    max: NotRequired[float]
