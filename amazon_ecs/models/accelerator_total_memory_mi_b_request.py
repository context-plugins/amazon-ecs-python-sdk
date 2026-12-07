from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AcceleratorTotalMemoryMiBRequest(SdkBaseModel):
    min: Optional[int] = UNSET
    """The minimum total accelerator memory in MiB. Instance types with less accelerator memory are excluded from
    selection."""

    max: Optional[int] = UNSET
    """The maximum total accelerator memory in MiB. Instance types with more accelerator memory are excluded from
    selection."""


class AcceleratorTotalMemoryMiBRequestDict(TypedDict):
    min: NotRequired[int]
    max: NotRequired[int]
