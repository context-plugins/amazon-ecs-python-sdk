from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteCapacityProviderRequest(SdkBaseModel):
    capacity_provider: str = Field(alias="capacityProvider")
    """The short name or full Amazon Resource Name (ARN) of the capacity provider to delete."""

    cluster: Optional[str] = UNSET
    """The name of the cluster that contains the capacity provider to delete. Managed instances capacity providers are
    cluster-scoped and can only be deleted from their associated cluster."""


class DeleteCapacityProviderRequestDict(TypedDict):
    capacity_provider: str
    cluster: NotRequired[str]
