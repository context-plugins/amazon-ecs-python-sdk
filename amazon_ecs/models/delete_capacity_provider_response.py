from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_provider import CapacityProvider, CapacityProviderDict


class DeleteCapacityProviderResponse(SdkBaseModel):
    capacity_provider: Optional[CapacityProvider] = Field(default=UNSET, alias="capacityProvider")


class DeleteCapacityProviderResponseDict(TypedDict):
    capacity_provider: NotRequired[CapacityProviderDict]
