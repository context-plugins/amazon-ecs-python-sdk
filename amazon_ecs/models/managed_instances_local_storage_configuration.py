from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ManagedInstancesLocalStorageConfiguration(SdkBaseModel):
    use_local_storage: Optional[bool] = Field(default=UNSET, alias="useLocalStorage")
    """Use instance store volumes for data storage when available. EBS volumes are not provisioned for data storage. If
    the container instance has multiple instance store volumes, a single data volume is created. Consider defining
    instance store requirements using the localStorage, localStorageTypes and totalLocalStorageGB properties."""


class ManagedInstancesLocalStorageConfigurationDict(TypedDict):
    use_local_storage: NotRequired[bool]
