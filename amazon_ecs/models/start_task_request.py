from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.propagate_tags_start_task_request import PropagateTagsStartTaskRequestOrStr
from .network_configuration import NetworkConfiguration, NetworkConfigurationDict
from .tag_model import TagModel, TagModelDict
from .task_override import TaskOverride, TaskOverrideDict
from .task_volume_configuration import TaskVolumeConfiguration, TaskVolumeConfigurationDict


class StartTaskRequest(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The short name or full Amazon Resource Name (ARN) of the cluster where to start your task. If you do not specify
    a cluster, the default cluster is assumed."""

    container_instances: list[str] = Field(alias="containerInstances")
    """The container instance IDs or full ARN entries for the container instances where you would like to place your
    task. You can specify up to 10 container instances."""

    enable_ecs_managed_tags: Optional[bool] = Field(default=UNSET, alias="enableECSManagedTags")
    """Specifies whether to use Amazon ECS managed tags for the task. For more information, see Tagging Your Amazon ECS
    Resources in the Amazon Elastic Container Service Developer Guide."""

    enable_execute_command: Optional[bool] = Field(default=UNSET, alias="enableExecuteCommand")
    """Whether or not the execute command functionality is turned on for the task. If true, this turns on the execute
    command functionality on all containers in the task."""

    group: Optional[str] = UNSET
    """The name of the task group to associate with the task. The default value is the family name of the task
    definition (for example, family:my-family-name)."""

    network_configuration: Optional[NetworkConfiguration] = Field(default=UNSET, alias="networkConfiguration")
    overrides: Optional[TaskOverride] = UNSET
    propagate_tags: Optional[PropagateTagsStartTaskRequestOrStr] = Field(default=UNSET, alias="propagateTags")
    """Specifies whether to propagate the tags from the task definition or the service to the task. If no value is
    specified, the tags aren't propagated."""

    reference_id: Optional[str] = Field(default=UNSET, alias="referenceId")
    """This parameter is only used by Amazon ECS. It is not intended for use by customers."""

    started_by: Optional[str] = Field(default=UNSET, alias="startedBy")
    """An optional tag specified when a task is started. For example, if you automatically trigger a task to run a batch
    process job, you could apply a unique identifier for that job to your task with the startedBy parameter. You can
    then identify which tasks belong to that job by filtering the results of a ListTasks call with the startedBy value.
    Up to 36 letters (uppercase and lowercase), numbers, hyphens (-), forward slash (/), and underscores (_) are
    allowed. If a task is started by an Amazon ECS service, the startedBy parameter contains the deployment ID of the
    service that starts it."""

    tags: Optional[list[TagModel]] = UNSET
    """The metadata that you apply to the task to help you categorize and organize them. Each tag consists of a key and
    an optional value, both of which you define. The following basic restrictions apply to tags: Maximum number of tags
    per resource - 50 For each resource, each tag key must be unique, and each tag key can have only one value. Maximum
    key length - 128 Unicode characters in UTF-8 Maximum value length - 256 Unicode characters in UTF-8 If your tagging
    schema is used across multiple services and resources, remember that other services may have restrictions on allowed
    characters. Generally"""

    task_definition: str = Field(alias="taskDefinition")
    """The family and revision (family:revision) or full ARN of the task definition to start. If a revision isn't
    specified, the latest ACTIVE revision is used."""

    volume_configurations: Optional[list[TaskVolumeConfiguration]] = Field(default=UNSET, alias="volumeConfigurations")
    """The details of the volume that was configuredAtLaunch. You can configure the size, volumeType, IOPS, throughput,
    snapshot and encryption in TaskManagedEBSVolumeConfiguration. The name of the volume must match the name from the
    task definition."""


class StartTaskRequestDict(TypedDict):
    cluster: NotRequired[str]
    container_instances: list[str]
    enable_ecs_managed_tags: NotRequired[bool]
    enable_execute_command: NotRequired[bool]
    group: NotRequired[str]
    network_configuration: NotRequired[NetworkConfigurationDict]
    overrides: NotRequired[TaskOverrideDict]
    propagate_tags: NotRequired[PropagateTagsStartTaskRequestOrStr]
    reference_id: NotRequired[str]
    started_by: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    task_definition: str
    volume_configurations: NotRequired[list[TaskVolumeConfigurationDict]]
