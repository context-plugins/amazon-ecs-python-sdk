from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attachment import Attachment, AttachmentDict
from .capacity_provider_strategy_item import CapacityProviderStrategyItem, CapacityProviderStrategyItemDict
from .cluster_configuration import ClusterConfiguration, ClusterConfigurationDict
from .cluster_service_connect_defaults import ClusterServiceConnectDefaults, ClusterServiceConnectDefaultsDict
from .cluster_setting import ClusterSetting, ClusterSettingDict
from .key_value_pair import KeyValuePair, KeyValuePairDict
from .tag_model import TagModel, TagModelDict


class Cluster(SdkBaseModel):
    cluster_arn: Optional[str] = Field(default=UNSET, alias="clusterArn")
    """The Amazon Resource Name (ARN) that identifies the cluster. For more information about the ARN format, see Amazon
    Resource Name (ARN) in the Amazon ECS Developer Guide."""

    cluster_name: Optional[str] = Field(default=UNSET, alias="clusterName")
    """A user-generated string that you use to identify your cluster."""

    configuration: Optional[ClusterConfiguration] = UNSET
    status: Optional[str] = UNSET
    """The status of the cluster. The following are the possible states that are returned. ACTIVE The cluster is ready
    to accept tasks and if applicable you can register container instances with the cluster. PROVISIONING The cluster
    has capacity providers that are associated with it and the resources needed for the capacity provider are being
    created. DEPROVISIONING The cluster has capacity providers that are associated with it and the resources needed for
    the capacity provider are being deleted. FAILED The cluster has capacity providers that are associated with it and
    the resources needed for the ca"""

    registered_container_instances_count: Optional[int] = Field(
        default=UNSET, alias="registeredContainerInstancesCount"
    )
    """The number of container instances registered into the cluster. This includes container instances in both ACTIVE
    and DRAINING status."""

    running_tasks_count: Optional[int] = Field(default=UNSET, alias="runningTasksCount")
    """The number of tasks in the cluster that are in the RUNNING state."""

    pending_tasks_count: Optional[int] = Field(default=UNSET, alias="pendingTasksCount")
    """The number of tasks in the cluster that are in the PENDING state."""

    active_services_count: Optional[int] = Field(default=UNSET, alias="activeServicesCount")
    """The number of services that are running on the cluster in an ACTIVE state. You can view these services with
    ListServices."""

    statistics: Optional[list[KeyValuePair]] = UNSET
    """Additional information about your clusters that are separated by launch type. They include the following:
    runningEC2TasksCount RunningFargateTasksCount pendingEC2TasksCount pendingFargateTasksCount activeEC2ServiceCount
    activeFargateServiceCount drainingEC2ServiceCount drainingFargateServiceCount"""

    tags: Optional[list[TagModel]] = UNSET
    """The metadata that you apply to the cluster to help you categorize and organize them. Each tag consists of a key
    and an optional value. You define both. The following basic restrictions apply to tags: Maximum number of tags per
    resource - 50 For each resource, each tag key must be unique, and each tag key can have only one value. Maximum key
    length - 128 Unicode characters in UTF-8 Maximum value length - 256 Unicode characters in UTF-8 If your tagging
    schema is used across multiple services and resources, remember that other services may have restrictions on allowed
    characters. Generally allowe"""

    settings: Optional[list[ClusterSetting]] = UNSET
    """The settings for the cluster. This parameter indicates whether CloudWatch Container Insights is on or off for a
    cluster."""

    capacity_providers: Optional[list[str]] = Field(default=UNSET, alias="capacityProviders")
    """The capacity providers associated with the cluster."""

    default_capacity_provider_strategy: Optional[list[CapacityProviderStrategyItem]] = Field(
        default=UNSET, alias="defaultCapacityProviderStrategy"
    )
    """The default capacity provider strategy for the cluster. When services or tasks are run in the cluster with no
    launch type or capacity provider strategy specified, the default capacity provider strategy is used."""

    attachments: Optional[list[Attachment]] = UNSET
    """The resources attached to a cluster. When using a capacity provider with a cluster, the capacity provider and
    associated resources are returned as cluster attachments."""

    attachments_status: Optional[str] = Field(default=UNSET, alias="attachmentsStatus")
    """The status of the capacity providers associated with the cluster. The following are the states that are returned.
    UPDATE_IN_PROGRESS The available capacity providers for the cluster are updating. UPDATE_COMPLETE The capacity
    providers have successfully updated. UPDATE_FAILED The capacity provider updates failed."""

    service_connect_defaults: Optional[ClusterServiceConnectDefaults] = Field(
        default=UNSET, alias="serviceConnectDefaults"
    )


class ClusterDict(TypedDict):
    cluster_arn: NotRequired[str]
    cluster_name: NotRequired[str]
    configuration: NotRequired[ClusterConfigurationDict]
    status: NotRequired[str]
    registered_container_instances_count: NotRequired[int]
    running_tasks_count: NotRequired[int]
    pending_tasks_count: NotRequired[int]
    active_services_count: NotRequired[int]
    statistics: NotRequired[list[KeyValuePairDict]]
    tags: NotRequired[list[TagModelDict]]
    settings: NotRequired[list[ClusterSettingDict]]
    capacity_providers: NotRequired[list[str]]
    default_capacity_provider_strategy: NotRequired[list[CapacityProviderStrategyItemDict]]
    attachments: NotRequired[list[AttachmentDict]]
    attachments_status: NotRequired[str]
    service_connect_defaults: NotRequired[ClusterServiceConnectDefaultsDict]
