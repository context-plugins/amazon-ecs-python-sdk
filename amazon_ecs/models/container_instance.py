from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .attachment import Attachment, AttachmentDict
from .attribute import Attribute, AttributeDict
from .container_instance_health_status import ContainerInstanceHealthStatus, ContainerInstanceHealthStatusDict
from .enums.agent_update_status import AgentUpdateStatusOrStr
from .gpu_device import GpuDevice, GpuDeviceDict
from .resource import Resource, ResourceDict
from .tag_model import TagModel, TagModelDict
from .version_info import VersionInfo, VersionInfoDict


class ContainerInstance(SdkBaseModel):
    container_instance_arn: Optional[str] = Field(default=UNSET, alias="containerInstanceArn")
    """The Amazon Resource Name (ARN) of the container instance. For more information about the ARN format, see Amazon
    Resource Name (ARN) in the Amazon ECS Developer Guide."""

    ec2_instance_id: Optional[str] = Field(default=UNSET, alias="ec2InstanceId")
    """The ID of the container instance. For Amazon EC2 instances, this value is the Amazon EC2 instance ID. For
    external instances, this value is the Amazon Web Services Systems Manager managed instance ID."""

    capacity_provider_name: Optional[str] = Field(default=UNSET, alias="capacityProviderName")
    """The capacity provider that's associated with the container instance."""

    version: Optional[int] = UNSET
    """The version counter for the container instance. Every time a container instance experiences a change that
    triggers a CloudWatch event, the version counter is incremented. If you're replicating your Amazon ECS container
    instance state with CloudWatch Events, you can compare the version of a container instance reported by the Amazon
    ECS APIs with the version reported in CloudWatch Events for the container instance (inside the detail object) to
    verify that the version in your event stream is current."""

    version_info: Optional[VersionInfo] = Field(default=UNSET, alias="versionInfo")
    remaining_resources: Optional[list[Resource]] = Field(default=UNSET, alias="remainingResources")
    """For CPU and memory resource types, this parameter describes the remaining CPU and memory that wasn't already
    allocated to tasks and is therefore available for new tasks. For port resource types, this parameter describes the
    ports that were reserved by the Amazon ECS container agent (at instance registration time) and any task containers
    that have reserved port mappings on the host (with the host or bridge network mode). Any port that's not specified
    here is available for new tasks."""

    registered_resources: Optional[list[Resource]] = Field(default=UNSET, alias="registeredResources")
    """For CPU and memory resource types, this parameter describes the amount of each resource that was available on the
    container instance when the container agent registered it with Amazon ECS. This value represents the total amount of
    CPU and memory that can be allocated on this container instance to tasks. For port resource types, this parameter
    describes the ports that were reserved by the Amazon ECS container agent when it registered the container instance
    with Amazon ECS."""

    status: Optional[str] = UNSET
    """The status of the container instance. The valid values are REGISTERING, REGISTRATION_FAILED, ACTIVE, INACTIVE,
    DEREGISTERING, or DRAINING. If your account has opted in to the awsvpcTrunking account setting, then any newly
    registered container instance will transition to a REGISTERING status while the trunk elastic network interface is
    provisioned for the instance. If the registration fails, the instance will transition to a REGISTRATION_FAILED
    status. You can describe the container instance and see the reason for failure in the statusReason parameter. Once
    the container instance is terminated,"""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason that the container instance reached its current status."""

    agent_connected: Optional[bool] = Field(default=UNSET, alias="agentConnected")
    """This parameter returns true if the agent is connected to Amazon ECS. An instance with an agent that may be
    unhealthy or stopped return false. Only instances connected to an agent can accept task placement requests."""

    running_tasks_count: Optional[int] = Field(default=UNSET, alias="runningTasksCount")
    """The number of tasks on the container instance that have a desired status (desiredStatus) of RUNNING."""

    pending_tasks_count: Optional[int] = Field(default=UNSET, alias="pendingTasksCount")
    """The number of tasks on the container instance that are in the PENDING status."""

    agent_update_status: Optional[AgentUpdateStatusOrStr] = Field(default=UNSET, alias="agentUpdateStatus")
    """The status of the most recent agent update. If an update wasn't ever requested, this value is NULL."""

    attributes: Optional[list[Attribute]] = UNSET
    """The attributes set for the container instance, either by the Amazon ECS container agent at instance registration
    or manually with the PutAttributes operation."""

    registered_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="registeredAt")
    """The Unix timestamp for the time when the container instance was registered."""

    attachments: Optional[list[Attachment]] = UNSET
    """The resources attached to a container instance, such as an elastic network interface."""

    tags: Optional[list[TagModel]] = UNSET
    """The metadata that you apply to the container instance to help you categorize and organize them. Each tag consists
    of a key and an optional value. You define both. The following basic restrictions apply to tags: Maximum number of
    tags per resource - 50 For each resource, each tag key must be unique, and each tag key can have only one value.
    Maximum key length - 128 Unicode characters in UTF-8 Maximum value length - 256 Unicode characters in UTF-8 If your
    tagging schema is used across multiple services and resources, remember that other services may have restrictions on
    allowed characters. Gener"""

    health_status: Optional[ContainerInstanceHealthStatus] = Field(default=UNSET, alias="healthStatus")
    gpu_devices: Optional[list[GpuDevice]] = Field(default=UNSET, alias="gpuDevices")
    """The state of each GPU on the container instance, including its sharing mode and available memory. This field is
    present only for container instances that support GPU sharing."""


class ContainerInstanceDict(TypedDict):
    container_instance_arn: NotRequired[str]
    ec2_instance_id: NotRequired[str]
    capacity_provider_name: NotRequired[str]
    version: NotRequired[int]
    version_info: NotRequired[VersionInfoDict]
    remaining_resources: NotRequired[list[ResourceDict]]
    registered_resources: NotRequired[list[ResourceDict]]
    status: NotRequired[str]
    status_reason: NotRequired[str]
    agent_connected: NotRequired[bool]
    running_tasks_count: NotRequired[int]
    pending_tasks_count: NotRequired[int]
    agent_update_status: NotRequired[AgentUpdateStatusOrStr]
    attributes: NotRequired[list[AttributeDict]]
    registered_at: NotRequired[RFC3339DateTime]
    attachments: NotRequired[list[AttachmentDict]]
    tags: NotRequired[list[TagModelDict]]
    health_status: NotRequired[ContainerInstanceHealthStatusDict]
    gpu_devices: NotRequired[list[GpuDeviceDict]]
