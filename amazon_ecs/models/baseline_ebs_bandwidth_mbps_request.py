from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BaselineEbsBandwidthMbpsRequest(SdkBaseModel):
    min: Optional[int] = UNSET
    """The minimum baseline Amazon EBS bandwidth in Mbps. Instance types with lower Amazon EBS bandwidth are excluded
    from selection."""

    max: Optional[int] = UNSET
    """The maximum baseline Amazon EBS bandwidth in Mbps. Instance types with higher Amazon EBS bandwidth are excluded
    from selection."""


class BaselineEbsBandwidthMbpsRequestDict(TypedDict):
    min: NotRequired[int]
    max: NotRequired[int]
