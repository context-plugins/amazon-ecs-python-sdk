from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .execute_command_configuration import ExecuteCommandConfiguration, ExecuteCommandConfigurationDict
from .managed_storage_configuration import ManagedStorageConfiguration, ManagedStorageConfigurationDict


class ClusterConfiguration(SdkBaseModel):
    execute_command_configuration: Optional[ExecuteCommandConfiguration] = Field(
        default=UNSET, alias="executeCommandConfiguration"
    )
    managed_storage_configuration: Optional[ManagedStorageConfiguration] = Field(
        default=UNSET, alias="managedStorageConfiguration"
    )


class ClusterConfigurationDict(TypedDict):
    execute_command_configuration: NotRequired[ExecuteCommandConfigurationDict]
    managed_storage_configuration: NotRequired[ManagedStorageConfigurationDict]
