from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_amazon_ec2_container_service_clusters_api import NameAmazonEc2ContainerServiceClustersApiOrStr


class ClusterSetting(SdkBaseModel):
    name: Optional[NameAmazonEc2ContainerServiceClustersApiOrStr] = UNSET
    """The name of the cluster setting. The value is containerInsights."""

    value: Optional[str] = UNSET
    """The value to set for the cluster setting. The supported values are enhanced, enabled, and disabled. To use
    Container Insights with enhanced observability, set the containerInsights account setting to enhanced. To use
    Container Insights, set the containerInsights account setting to enabled. If a cluster value is specified, it will
    override the containerInsights value set with PutAccountSetting or PutAccountSettingDefault."""


class ClusterSettingDict(TypedDict):
    name: NotRequired[NameAmazonEc2ContainerServiceClustersApiOrStr]
    value: NotRequired[str]
