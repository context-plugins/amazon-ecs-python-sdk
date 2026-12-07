from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cluster_setting import ClusterSetting, ClusterSettingDict


class UpdateClusterSettingsRequest(SdkBaseModel):
    cluster: str
    """The name of the cluster to modify the settings for."""

    settings: list[ClusterSetting]
    """The setting to use by default for a cluster. This parameter is used to turn on CloudWatch Container Insights for
    a cluster. If this value is specified, it overrides the containerInsights value set with PutAccountSetting or
    PutAccountSettingDefault. Currently, if you delete an existing cluster that does not have Container Insights turned
    on, and then create a new cluster with the same name with Container Insights tuned on, Container Insights will not
    actually be turned on. If you want to preserve the same name for your existing cluster and turn on Container
    Insights, you must wait 7 days before"""


class UpdateClusterSettingsRequestDict(TypedDict):
    cluster: str
    settings: list[ClusterSettingDict]
