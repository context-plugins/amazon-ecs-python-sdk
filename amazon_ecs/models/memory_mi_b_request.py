from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MemoryMiBRequest(SdkBaseModel):
    min: int
    """The minimum amount of memory in MiB. Instance types with less memory than this value are excluded from
    selection."""

    max: Optional[int] = UNSET
    """The maximum amount of memory in MiB. Instance types with more memory than this value are excluded from
    selection."""


class MemoryMiBRequestDict(TypedDict):
    min: int
    max: NotRequired[int]
