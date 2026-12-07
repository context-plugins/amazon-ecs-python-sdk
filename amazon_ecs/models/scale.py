from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.unit import UnitOrStr


class Scale(SdkBaseModel):
    value: Optional[float] = UNSET
    """The value, specified as a percent total of a service's desiredCount, to scale the task set. Accepted values are
    numbers between 0 and 100."""

    unit: Optional[UnitOrStr] = UNSET
    """The unit of measure for the scale value."""


class ScaleDict(TypedDict):
    value: NotRequired[float]
    unit: NotRequired[UnitOrStr]
