from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TotalLocalStorageGbRequest(SdkBaseModel):
    min: Optional[float] = UNSET
    """The minimum total local storage in GB. Instance types with less local storage are excluded from selection."""

    max: Optional[float] = UNSET
    """The maximum total local storage in GB. Instance types with more local storage are excluded from selection."""


class TotalLocalStorageGbRequestDict(TypedDict):
    min: NotRequired[float]
    max: NotRequired[float]
