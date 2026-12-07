from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ManagedInstancesStorageConfiguration(SdkBaseModel):
    storage_size_gi_b: Optional[int] = Field(default=UNSET, alias="storageSizeGiB")
    """The size of the data volume."""


class ManagedInstancesStorageConfigurationDict(TypedDict):
    storage_size_gi_b: NotRequired[int]
