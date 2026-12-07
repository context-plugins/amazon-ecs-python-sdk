from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .daemon_deployment_configuration import DaemonDeploymentConfiguration, DaemonDeploymentConfigurationDict
from .enums.propagate_tags_amazon_ec2_container_service_daemon_api import (
    PropagateTagsAmazonEc2ContainerServiceDaemonApiOrStr,
)
from .tag_model import TagModel, TagModelDict


class CreateDaemonRequest(SdkBaseModel):
    daemon_name: str = Field(alias="daemonName")
    """The name of the daemon. Up to 255 letters (uppercase and lowercase), numbers, underscores, and hyphens are
    allowed."""

    cluster_arn: Optional[str] = Field(default=UNSET, alias="clusterArn")
    """The Amazon Resource Name (ARN) of the cluster to create the daemon in."""

    daemon_task_definition_arn: str = Field(alias="daemonTaskDefinitionArn")
    """The Amazon Resource Name (ARN) of the daemon task definition to use for the daemon."""

    capacity_provider_arns: list[str] = Field(alias="capacityProviderArns")
    """The Amazon Resource Names (ARNs) of the capacity providers to associate with the daemon. The daemon deploys tasks
    on container instances managed by these capacity providers."""

    deployment_configuration: Optional[DaemonDeploymentConfiguration] = Field(
        default=UNSET, alias="deploymentConfiguration"
    )
    tags: Optional[list[TagModel]] = UNSET
    """The metadata that you apply to the daemon to help you categorize and organize them. Each tag consists of a key
    and an optional value. You define both of them. The following basic restrictions apply to tags: Maximum number of
    tags per resource - 50 For each resource, each tag key must be unique, and each tag key can have only one value.
    Maximum key length - 128 Unicode characters in UTF-8 Maximum value length - 256 Unicode characters in UTF-8 If your
    tagging schema is used across multiple services and resources, remember that other services may have restrictions on
    allowed characters. Generally"""

    propagate_tags: Optional[PropagateTagsAmazonEc2ContainerServiceDaemonApiOrStr] = Field(
        default=UNSET, alias="propagateTags"
    )
    """Specifies whether to propagate the tags from the daemon to the daemon tasks. If you don't specify a value, the
    tags aren't propagated. You can only propagate tags to daemon tasks during task creation. To add tags to a task
    after task creation, use the TagResource API action."""

    enable_ecs_managed_tags: Optional[bool] = Field(default=UNSET, alias="enableECSManagedTags")
    """Specifies whether to turn on Amazon ECS managed tags for the tasks in the daemon. For more information, see
    Tagging your Amazon ECS resources in the Amazon Elastic Container Service Developer Guide."""

    enable_execute_command: Optional[bool] = Field(default=UNSET, alias="enableExecuteCommand")
    """Determines whether the execute command functionality is turned on for the daemon. If true, the execute command
    functionality is turned on for all tasks in the daemon."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """An identifier that you provide to ensure the idempotency of the request. It must be unique and is case sensitive.
    Up to 36 ASCII characters in the range of 33-126 (inclusive) are allowed."""

    critical: Optional[bool] = UNSET
    """If the critical parameter of a daemon is true, and the daemon task fails, stops, or becomes unhealthy, Amazon ECS
    drains the container instance and stops the other tasks running on it. If the critical parameter is false, the
    daemon task failure doesn't affect the other tasks on the instance. The default value is true. A non-critical daemon
    doesn't block instance registration. The container instance becomes active and continues to run your other tasks,
    whether the daemon task fails during scale-out or during a deployment. Amazon ECS emits an EventBridge event when a
    daemon task fails to start,"""


class CreateDaemonRequestDict(TypedDict):
    daemon_name: str
    cluster_arn: NotRequired[str]
    daemon_task_definition_arn: str
    capacity_provider_arns: list[str]
    deployment_configuration: NotRequired[DaemonDeploymentConfigurationDict]
    tags: NotRequired[list[TagModelDict]]
    propagate_tags: NotRequired[PropagateTagsAmazonEc2ContainerServiceDaemonApiOrStr]
    enable_ecs_managed_tags: NotRequired[bool]
    enable_execute_command: NotRequired[bool]
    client_token: NotRequired[str]
    critical: NotRequired[bool]
