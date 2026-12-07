from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VCpuCountRangeRequest(SdkBaseModel):
    min: int
    """The minimum number of vCPUs. Instance types with fewer vCPUs than this value are excluded from selection."""

    max: Optional[int] = UNSET
    """The maximum number of vCPUs. Instance types with more vCPUs than this value are excluded from selection."""


class VCpuCountRangeRequestDict(TypedDict):
    min: int
    max: NotRequired[int]
