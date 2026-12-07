from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cluster_configuration import ClusterConfiguration, ClusterConfigurationDict
from .cluster_service_connect_defaults_request import (
    ClusterServiceConnectDefaultsRequest,
    ClusterServiceConnectDefaultsRequestDict,
)
from .cluster_setting import ClusterSetting, ClusterSettingDict


class UpdateClusterRequest(SdkBaseModel):
    cluster: str
    """The name of the cluster to modify the settings for."""

    settings: Optional[list[ClusterSetting]] = UNSET
    """The cluster settings for your cluster."""

    configuration: Optional[ClusterConfiguration] = UNSET
    service_connect_defaults: Optional[ClusterServiceConnectDefaultsRequest] = Field(
        default=UNSET, alias="serviceConnectDefaults"
    )


class UpdateClusterRequestDict(TypedDict):
    cluster: str
    settings: NotRequired[list[ClusterSettingDict]]
    configuration: NotRequired[ClusterConfigurationDict]
    service_connect_defaults: NotRequired[ClusterServiceConnectDefaultsRequestDict]
