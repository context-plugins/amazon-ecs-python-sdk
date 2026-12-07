from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MemoryGiBPerVCpuRequest(SdkBaseModel):
    min: Optional[float] = UNSET
    """The minimum amount of memory per vCPU in GiB. Instance types with a lower memory-to-vCPU ratio are excluded from
    selection."""

    max: Optional[float] = UNSET
    """The maximum amount of memory per vCPU in GiB. Instance types with a higher memory-to-vCPU ratio are excluded from
    selection."""


class MemoryGiBPerVCpuRequestDict(TypedDict):
    min: NotRequired[float]
    max: NotRequired[float]
