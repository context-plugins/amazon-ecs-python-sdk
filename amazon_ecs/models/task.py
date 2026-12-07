from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .attachment import Attachment, AttachmentDict
from .attribute import Attribute, AttributeDict
from .container import Container, ContainerDict
from .enums.connectivity import ConnectivityOrStr
from .enums.health_status_task import HealthStatusTaskOrStr
from .enums.launch_type_amazon_ec2_container_service_tasks_api import LaunchTypeAmazonEc2ContainerServiceTasksApiOrStr
from .enums.stop_code import StopCodeOrStr
from .ephemeral_storage import EphemeralStorage, EphemeralStorageDict
from .inference_accelerator import InferenceAccelerator, InferenceAcceleratorDict
from .tag_model import TagModel, TagModelDict
from .task_ephemeral_storage import TaskEphemeralStorage, TaskEphemeralStorageDict
from .task_override import TaskOverride, TaskOverrideDict
from .trusted_execution_summary import TrustedExecutionSummary, TrustedExecutionSummaryDict


class Task(SdkBaseModel):
    attachments: Optional[list[Attachment]] = UNSET
    """The Elastic Network Adapter that's associated with the task if the task uses the awsvpc network mode."""

    attributes: Optional[list[Attribute]] = UNSET
    """The attributes of the task"""

    availability_zone: Optional[str] = Field(default=UNSET, alias="availabilityZone")
    """The Availability Zone for the task."""

    capacity_provider_name: Optional[str] = Field(default=UNSET, alias="capacityProviderName")
    """The capacity provider that's associated with the task."""

    cluster_arn: Optional[str] = Field(default=UNSET, alias="clusterArn")
    """The ARN of the cluster that hosts the task."""

    connectivity: Optional[ConnectivityOrStr] = UNSET
    """The connectivity status of a task."""

    connectivity_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="connectivityAt")
    """The Unix timestamp for the time when the task last went into CONNECTED status."""

    container_instance_arn: Optional[str] = Field(default=UNSET, alias="containerInstanceArn")
    """The ARN of the container instances that host the task."""

    containers: Optional[list[Container]] = UNSET
    """The containers that's associated with the task."""

    cpu: Optional[str] = UNSET
    """The number of CPU units used by the task as expressed in a task definition. It can be expressed as an integer
    using CPU units (for example, 1024). It can also be expressed as a string using vCPUs (for example, 1 vCPU or 1
    vcpu). String values are converted to an integer that indicates the CPU units when the task definition is
    registered. If you're using the EC2 launch type or the external launch type, this field is optional. Supported
    values are between 128 CPU units (0.125 vCPUs) and 196608 CPU units (192 vCPUs). If you do not specify a value, the
    parameter is ignored. This field is required"""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The Unix timestamp for the time when the task was created. More specifically, it's for the time when the task
    entered the PENDING state."""

    desired_status: Optional[str] = Field(default=UNSET, alias="desiredStatus")
    """The desired status of the task. For more information, see Task Lifecycle."""

    enable_execute_command: Optional[bool] = Field(default=UNSET, alias="enableExecuteCommand")
    """Determines whether execute command functionality is turned on for this task. If true, execute command
    functionality is turned on all the containers in the task."""

    execution_stopped_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="executionStoppedAt")
    """The Unix timestamp for the time when the task execution stopped."""

    group: Optional[str] = UNSET
    """The name of the task group that's associated with the task."""

    health_status: Optional[HealthStatusTaskOrStr] = Field(default=UNSET, alias="healthStatus")
    """The health status for the task. It's determined by the health of the essential containers in the task. If all
    essential containers in the task are reporting as HEALTHY, the task status also reports as HEALTHY. If any essential
    containers in the task are reporting as UNHEALTHY or UNKNOWN, the task status also reports as UNHEALTHY or UNKNOWN.
    The Amazon ECS container agent doesn't monitor or report on Docker health checks that are embedded in a container
    image and not specified in the container definition. For example, this includes those specified in a parent image or
    from the image's Dockerfil"""

    inference_accelerators: Optional[list[InferenceAccelerator]] = Field(default=UNSET, alias="inferenceAccelerators")
    """The Elastic Inference accelerator that's associated with the task."""

    last_status: Optional[str] = Field(default=UNSET, alias="lastStatus")
    """The last known status for the task. For more information, see Task Lifecycle."""

    launch_type: Optional[LaunchTypeAmazonEc2ContainerServiceTasksApiOrStr] = Field(default=UNSET, alias="launchType")
    """The infrastructure where your task runs on. For more information, see Amazon ECS launch types in the Amazon
    Elastic Container Service Developer Guide."""

    memory: Optional[str] = UNSET
    """The amount of memory (in MiB) that the task uses as expressed in a task definition. It can be expressed as an
    integer using MiB (for example, 1024). If it's expressed as a string using GB (for example, 1GB or 1 GB), it's
    converted to an integer indicating the MiB when the task definition is registered. If you use the EC2 launch type,
    this field is optional. If you use the Fargate launch type, this field is required. You must use one of the
    following values. The value that you choose determines the range of supported values for the cpu parameter. 512 (0.5
    GB), 1024 (1 GB), 2048 (2 GB) - Availab"""

    overrides: Optional[TaskOverride] = UNSET
    platform_version: Optional[str] = Field(default=UNSET, alias="platformVersion")
    """The platform version where your task runs on. A platform version is only specified for tasks that use the Fargate
    launch type. If you didn't specify one, the LATEST platform version is used. For more information, see Fargate
    Platform Versions in the Amazon Elastic Container Service Developer Guide."""

    platform_family: Optional[str] = Field(default=UNSET, alias="platformFamily")
    """The operating system that your tasks are running on. A platform family is specified only for tasks that use the
    Fargate launch type. All tasks that run as part of this service must use the same platformFamily value as the
    service (for example, LINUX.)."""

    pull_started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="pullStartedAt")
    """The Unix timestamp for the time when the container image pull began."""

    pull_stopped_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="pullStoppedAt")
    """The Unix timestamp for the time when the container image pull completed."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The Unix timestamp for the time when the task started. More specifically, it's for the time when the task
    transitioned from the PENDING state to the RUNNING state."""

    started_by: Optional[str] = Field(default=UNSET, alias="startedBy")
    """The tag specified when a task is started. If an Amazon ECS service started the task, the startedBy parameter
    contains the deployment ID of that service."""

    stop_code: Optional[StopCodeOrStr] = Field(default=UNSET, alias="stopCode")
    """The stop code indicating why a task was stopped. The stoppedReason might contain additional details. For more
    information about stop code, see Stopped tasks error codes in the Amazon ECS Developer Guide."""

    stopped_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="stoppedAt")
    """The Unix timestamp for the time when the task was stopped. More specifically, it's for the time when the task
    transitioned from the RUNNING state to the STOPPED state."""

    stopped_reason: Optional[str] = Field(default=UNSET, alias="stoppedReason")
    """The reason that the task was stopped."""

    stopping_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="stoppingAt")
    """The Unix timestamp for the time when the task stops. More specifically, it's for the time when the task
    transitions from the RUNNING state to STOPPING."""

    tags: Optional[list[TagModel]] = UNSET
    """The metadata that you apply to the task to help you categorize and organize the task. Each tag consists of a key
    and an optional value. You define both the key and value. The following basic restrictions apply to tags: Maximum
    number of tags per resource - 50 For each resource, each tag key must be unique, and each tag key can have only one
    value. Maximum key length - 128 Unicode characters in UTF-8 Maximum value length - 256 Unicode characters in UTF-8
    If your tagging schema is used across multiple services and resources, remember that other services may have
    restrictions on allowed character"""

    task_arn: Optional[str] = Field(default=UNSET, alias="taskArn")
    """The Amazon Resource Name (ARN) of the task."""

    task_definition_arn: Optional[str] = Field(default=UNSET, alias="taskDefinitionArn")
    """The ARN of the task definition that creates the task."""

    version: Optional[int] = UNSET
    """The version counter for the task. Every time a task experiences a change that starts a CloudWatch event, the
    version counter is incremented. If you replicate your Amazon ECS task state with CloudWatch Events, you can compare
    the version of a task reported by the Amazon ECS API actions with the version reported in CloudWatch Events for the
    task (inside the detail object) to verify that the version in your event stream is current."""

    ephemeral_storage: Optional[EphemeralStorage] = Field(default=UNSET, alias="ephemeralStorage")
    fargate_ephemeral_storage: Optional[TaskEphemeralStorage] = Field(default=UNSET, alias="fargateEphemeralStorage")
    trusted_execution_summary: Optional[TrustedExecutionSummary] = Field(default=UNSET, alias="trustedExecutionSummary")


class TaskDict(TypedDict):
    attachments: NotRequired[list[AttachmentDict]]
    attributes: NotRequired[list[AttributeDict]]
    availability_zone: NotRequired[str]
    capacity_provider_name: NotRequired[str]
    cluster_arn: NotRequired[str]
    connectivity: NotRequired[ConnectivityOrStr]
    connectivity_at: NotRequired[RFC3339DateTime]
    container_instance_arn: NotRequired[str]
    containers: NotRequired[list[ContainerDict]]
    cpu: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    desired_status: NotRequired[str]
    enable_execute_command: NotRequired[bool]
    execution_stopped_at: NotRequired[RFC3339DateTime]
    group: NotRequired[str]
    health_status: NotRequired[HealthStatusTaskOrStr]
    inference_accelerators: NotRequired[list[InferenceAcceleratorDict]]
    last_status: NotRequired[str]
    launch_type: NotRequired[LaunchTypeAmazonEc2ContainerServiceTasksApiOrStr]
    memory: NotRequired[str]
    overrides: NotRequired[TaskOverrideDict]
    platform_version: NotRequired[str]
    platform_family: NotRequired[str]
    pull_started_at: NotRequired[RFC3339DateTime]
    pull_stopped_at: NotRequired[RFC3339DateTime]
    started_at: NotRequired[RFC3339DateTime]
    started_by: NotRequired[str]
    stop_code: NotRequired[StopCodeOrStr]
    stopped_at: NotRequired[RFC3339DateTime]
    stopped_reason: NotRequired[str]
    stopping_at: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
    task_arn: NotRequired[str]
    task_definition_arn: NotRequired[str]
    version: NotRequired[int]
    ephemeral_storage: NotRequired[EphemeralStorageDict]
    fargate_ephemeral_storage: NotRequired[TaskEphemeralStorageDict]
    trusted_execution_summary: NotRequired[TrustedExecutionSummaryDict]
