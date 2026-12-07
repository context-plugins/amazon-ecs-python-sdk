from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AcceleratorCountRequest(SdkBaseModel):
    min: Optional[int] = UNSET
    """The minimum number of accelerators. Instance types with fewer accelerators are excluded from selection."""

    max: Optional[int] = UNSET
    """The maximum number of accelerators. Instance types with more accelerators are excluded from selection."""


class AcceleratorCountRequestDict(TypedDict):
    min: NotRequired[int]
    max: NotRequired[int]
