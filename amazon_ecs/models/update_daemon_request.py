from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .daemon_deployment_configuration import DaemonDeploymentConfiguration, DaemonDeploymentConfigurationDict
from .enums.propagate_tags_update_daemon_request import PropagateTagsUpdateDaemonRequestOrStr


class UpdateDaemonRequest(SdkBaseModel):
    daemon_arn: str = Field(alias="daemonArn")
    """The Amazon Resource Name (ARN) of the daemon to update."""

    daemon_task_definition_arn: str = Field(alias="daemonTaskDefinitionArn")
    """The Amazon Resource Name (ARN) of the daemon task definition to use for the updated daemon."""

    capacity_provider_arns: list[str] = Field(alias="capacityProviderArns")
    """The Amazon Resource Names (ARNs) of the capacity providers to associate with the daemon."""

    deployment_configuration: Optional[DaemonDeploymentConfiguration] = Field(
        default=UNSET, alias="deploymentConfiguration"
    )
    propagate_tags: Optional[PropagateTagsUpdateDaemonRequestOrStr] = Field(default=UNSET, alias="propagateTags")
    """Specifies whether to propagate the tags from the daemon to the daemon tasks. If you don't specify a value, the
    tags aren't propagated. You can only propagate tags to daemon tasks during task creation."""

    enable_ecs_managed_tags: Optional[bool] = Field(default=UNSET, alias="enableECSManagedTags")
    """Specifies whether to turn on Amazon ECS managed tags for the tasks in the daemon. For more information, see
    Tagging your Amazon ECS resources in the Amazon Elastic Container Service Developer Guide."""

    enable_execute_command: Optional[bool] = Field(default=UNSET, alias="enableExecuteCommand")
    """If true, the execute command functionality is turned on for all tasks in the daemon. If false, the execute
    command functionality is turned off."""

    critical: Optional[bool] = UNSET
    """If the critical parameter of a daemon is true, and the daemon task fails, stops, or becomes unhealthy, Amazon ECS
    drains the container instance and stops the other tasks running on it. If the critical parameter is false, the
    daemon task failure doesn't affect the other tasks on the instance. The default value is true. A non-critical daemon
    doesn't block instance registration. The container instance becomes active and continues to run your other tasks,
    whether the daemon task fails during scale-out or during a deployment. Amazon ECS emits an EventBridge event when a
    daemon task fails to start,"""


class UpdateDaemonRequestDict(TypedDict):
    daemon_arn: str
    daemon_task_definition_arn: str
    capacity_provider_arns: list[str]
    deployment_configuration: NotRequired[DaemonDeploymentConfigurationDict]
    propagate_tags: NotRequired[PropagateTagsUpdateDaemonRequestOrStr]
    enable_ecs_managed_tags: NotRequired[bool]
    enable_execute_command: NotRequired[bool]
    critical: NotRequired[bool]
