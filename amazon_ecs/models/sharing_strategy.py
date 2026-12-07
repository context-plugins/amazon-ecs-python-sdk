from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .nvidia_mps_allocation import NvidiaMpsAllocation, NvidiaMpsAllocationDict


class SharingStrategy(SdkBaseModel):
    """Exactly one member is set."""

    nvidia_mps: Optional[NvidiaMpsAllocation] = Field(default=UNSET, alias="nvidiaMps")


class SharingStrategyDict(TypedDict):
    nvidia_mps: NotRequired[NvidiaMpsAllocationDict]
