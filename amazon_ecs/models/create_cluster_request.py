from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_provider_strategy_item import CapacityProviderStrategyItem, CapacityProviderStrategyItemDict
from .cluster_configuration import ClusterConfiguration, ClusterConfigurationDict
from .cluster_service_connect_defaults_request import (
    ClusterServiceConnectDefaultsRequest,
    ClusterServiceConnectDefaultsRequestDict,
)
from .cluster_setting import ClusterSetting, ClusterSettingDict
from .tag_model import TagModel, TagModelDict


class CreateClusterRequest(SdkBaseModel):
    cluster_name: Optional[str] = Field(default=UNSET, alias="clusterName")
    """The name of your cluster. If you don't specify a name for your cluster, you create a cluster that's named
    default. Up to 255 letters (uppercase and lowercase), numbers, underscores, and hyphens are allowed."""

    tags: Optional[list[TagModel]] = UNSET
    """The metadata that you apply to the cluster to help you categorize and organize them. Each tag consists of a key
    and an optional value. You define both. The following basic restrictions apply to tags: Maximum number of tags per
    resource - 50 For each resource, each tag key must be unique, and each tag key can have only one value. Maximum key
    length - 128 Unicode characters in UTF-8 Maximum value length - 256 Unicode characters in UTF-8 If your tagging
    schema is used across multiple services and resources, remember that other services may have restrictions on allowed
    characters. Generally allowe"""

    settings: Optional[list[ClusterSetting]] = UNSET
    """The setting to use when creating a cluster. This parameter is used to turn on CloudWatch Container Insights for a
    cluster. If this value is specified, it overrides the containerInsights value set with PutAccountSetting or
    PutAccountSettingDefault."""

    configuration: Optional[ClusterConfiguration] = UNSET
    capacity_providers: Optional[list[str]] = Field(default=UNSET, alias="capacityProviders")
    """The short name of one or more capacity providers to associate with the cluster. A capacity provider must be
    associated with a cluster before it can be included as part of the default capacity provider strategy of the cluster
    or used in a capacity provider strategy when calling the CreateService or RunTask actions. If specifying a capacity
    provider that uses an Auto Scaling group, the capacity provider must be created but not associated with another
    cluster. New Auto Scaling group capacity providers can be created with the CreateCapacityProvider API operation. To
    use a Fargate capacity provider"""

    default_capacity_provider_strategy: Optional[list[CapacityProviderStrategyItem]] = Field(
        default=UNSET, alias="defaultCapacityProviderStrategy"
    )
    """The capacity provider strategy to set as the default for the cluster. After a default capacity provider strategy
    is set for a cluster, when you call the CreateService or RunTask APIs with no capacity provider strategy or launch
    type specified, the default capacity provider strategy for the cluster is used. If a default capacity provider
    strategy isn't defined for a cluster when it was created, it can be defined later with the
    PutClusterCapacityProviders API operation."""

    service_connect_defaults: Optional[ClusterServiceConnectDefaultsRequest] = Field(
        default=UNSET, alias="serviceConnectDefaults"
    )


class CreateClusterRequestDict(TypedDict):
    cluster_name: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    settings: NotRequired[list[ClusterSettingDict]]
    configuration: NotRequired[ClusterConfigurationDict]
    capacity_providers: NotRequired[list[str]]
    default_capacity_provider_strategy: NotRequired[list[CapacityProviderStrategyItemDict]]
    service_connect_defaults: NotRequired[ClusterServiceConnectDefaultsRequestDict]
