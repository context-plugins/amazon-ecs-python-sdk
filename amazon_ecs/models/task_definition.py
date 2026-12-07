from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .attribute import Attribute, AttributeDict
from .container_definition import ContainerDefinition, ContainerDefinitionDict
from .enums.compatibility import CompatibilityOrStr
from .enums.ipc_mode_amazon_ec2_container_service_task_definitions_api import (
    IpcModeAmazonEc2ContainerServiceTaskDefinitionsApiOrStr,
)
from .enums.network_mode import NetworkModeOrStr
from .enums.pid_mode_amazon_ec2_container_service_task_definitions_api import (
    PidModeAmazonEc2ContainerServiceTaskDefinitionsApiOrStr,
)
from .enums.requires_compatibility import RequiresCompatibilityOrStr
from .enums.status_amazon_ec2_container_service_task_definitions_api import (
    StatusAmazonEc2ContainerServiceTaskDefinitionsApiOrStr,
)
from .ephemeral_storage import EphemeralStorage, EphemeralStorageDict
from .inference_accelerator import InferenceAccelerator, InferenceAcceleratorDict
from .proxy_configuration import ProxyConfiguration, ProxyConfigurationDict
from .runtime_platform import RuntimePlatform, RuntimePlatformDict
from .task_definition_placement_constraint import (
    TaskDefinitionPlacementConstraint,
    TaskDefinitionPlacementConstraintDict,
)
from .trusted_execution_configuration import TrustedExecutionConfiguration, TrustedExecutionConfigurationDict
from .volume import Volume, VolumeDict


class TaskDefinition(SdkBaseModel):
    task_definition_arn: Optional[str] = Field(default=UNSET, alias="taskDefinitionArn")
    """The full Amazon Resource Name (ARN) of the task definition."""

    container_definitions: Optional[list[ContainerDefinition]] = Field(default=UNSET, alias="containerDefinitions")
    """A list of container definitions in JSON format that describe the different containers that make up your task. For
    more information about container definition parameters and defaults, see Amazon ECS Task Definitions in the Amazon
    Elastic Container Service Developer Guide."""

    family: Optional[str] = UNSET
    """The name of a family that this task definition is registered to. Up to 255 characters are allowed. Letters (both
    uppercase and lowercase letters), numbers, hyphens (-), and underscores (_) are allowed. A family groups multiple
    versions of a task definition. Amazon ECS gives the first task definition that you registered to a family a revision
    number of 1. Amazon ECS gives sequential revision numbers to each task definition that you add."""

    task_role_arn: Optional[str] = Field(default=UNSET, alias="taskRoleArn")
    """The short name or full Amazon Resource Name (ARN) of the Identity and Access Management role that grants
    containers in the task permission to call Amazon Web Services APIs on your behalf. For informationabout the required
    IAM roles for Amazon ECS, see IAM roles for Amazon ECS in the Amazon Elastic Container Service Developer Guide."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """The Amazon Resource Name (ARN) of the task execution role that grants the Amazon ECS container agent permission
    to make Amazon Web Services API calls on your behalf. For informationabout the required IAM roles for Amazon ECS,
    see IAM roles for Amazon ECS in the Amazon Elastic Container Service Developer Guide."""

    network_mode: Optional[NetworkModeOrStr] = Field(default=UNSET, alias="networkMode")
    """The Docker networking mode to use for the containers in the task. The valid values are none, bridge, awsvpc, and
    host. If no network mode is specified, the default is bridge. For Amazon ECS tasks on Fargate, the awsvpc network
    mode is required. For Amazon ECS tasks on Amazon EC2 Linux instances, any network mode can be used. For Amazon ECS
    tasks on Amazon EC2 Windows instances, &lt;default&gt; or awsvpc can be used. If the network mode is set to none,
    you cannot specify port mappings in your container definitions, and the tasks containers do not have external
    connectivity. The host and awsvpc"""

    revision: Optional[int] = UNSET
    """The revision of the task in a particular family. The revision is a version number of a task definition in a
    family. When you register a task definition for the first time, the revision is 1. Each time that you register a new
    revision of a task definition in the same family, the revision value always increases by one. This is even if you
    deregistered previous revisions in this family."""

    volumes: Optional[list[Volume]] = UNSET
    """The list of data volume definitions for the task. For more information, see Using data volumes in tasks in the
    Amazon Elastic Container Service Developer Guide. The host and sourcePath parameters aren't supported for tasks run
    on Fargate."""

    status: Optional[StatusAmazonEc2ContainerServiceTaskDefinitionsApiOrStr] = UNSET
    """The status of the task definition."""

    requires_attributes: Optional[list[Attribute]] = Field(default=UNSET, alias="requiresAttributes")
    """The container instance attributes required by your task. When an Amazon EC2 instance is registered to your
    cluster, the Amazon ECS container agent assigns some standard attributes to the instance. You can apply custom
    attributes. These are specified as key-value pairs using the Amazon ECS console or the PutAttributes API. These
    attributes are used when determining task placement for tasks hosted on Amazon EC2 instances. For more information,
    see Attributes in the Amazon Elastic Container Service Developer Guide. This parameter isn't supported for tasks run
    on Fargate."""

    placement_constraints: Optional[list[TaskDefinitionPlacementConstraint]] = Field(
        default=UNSET, alias="placementConstraints"
    )
    """An array of placement constraint objects to use for tasks. This parameter isn't supported for tasks run on
    Fargate."""

    compatibilities: Optional[list[CompatibilityOrStr]] = UNSET
    """Amazon ECS validates the task definition parameters with those supported by the launch type. For more
    information, see Amazon ECS launch types in the Amazon Elastic Container Service Developer Guide."""

    runtime_platform: Optional[RuntimePlatform] = Field(default=UNSET, alias="runtimePlatform")
    requires_compatibilities: Optional[list[RequiresCompatibilityOrStr]] = Field(
        default=UNSET, alias="requiresCompatibilities"
    )
    """The task launch types the task definition was validated against. The valid values are MANAGED_INSTANCES, EC2,
    FARGATE, and EXTERNAL. For more information, see Amazon ECS launch types in the Amazon Elastic Container Service
    Developer Guide."""

    cpu: Optional[str] = UNSET
    """The number of cpu units used by the task. If you use the EC2 launch type, this field is optional. Any value can
    be used. If you use the Fargate launch type, this field is required. You must use one of the following values. The
    value that you choose determines your range of valid values for the memory parameter. If you're using the EC2 launch
    type or the external launch type, this field is optional. Supported values are between 128 CPU units (0.125 vCPUs)
    and 196608 CPU units (192 vCPUs). This field is required for Fargate. For information about the valid values, see
    Task size in the Amazon Ela"""

    memory: Optional[str] = UNSET
    """The amount (in MiB) of memory used by the task. If your tasks runs on Amazon EC2 instances, you must specify
    either a task-level memory value or a container-level memory value. This field is optional and any value can be
    used. If a task-level memory value is specified, the container-level memory value is optional. For more information
    regarding container-level memory and memory reservation, see ContainerDefinition. If your tasks runs on Fargate,
    this field is required. You must use one of the following values. The value you choose determines your range of
    valid values for the cpu parameter. 51"""

    inference_accelerators: Optional[list[InferenceAccelerator]] = Field(default=UNSET, alias="inferenceAccelerators")
    """The Elastic Inference accelerator that's associated with the task."""

    pid_mode: Optional[PidModeAmazonEc2ContainerServiceTaskDefinitionsApiOrStr] = Field(default=UNSET, alias="pidMode")
    """The process namespace to use for the containers in the task. The valid values are host or task. On Fargate for
    Linux containers, the only valid value is task. For example, monitoring sidecars might need pidMode to access
    information about other containers running in the same task. If host is specified, all containers within the tasks
    that specified the host PID mode on the same container instance share the same process namespace with the host
    Amazon EC2 instance. If task is specified, all containers within the specified task share the same process
    namespace. If no value is specified, the The d"""

    ipc_mode: Optional[IpcModeAmazonEc2ContainerServiceTaskDefinitionsApiOrStr] = Field(default=UNSET, alias="ipcMode")
    """The IPC resource namespace to use for the containers in the task. The valid values are host, task, or none. If
    host is specified, then all containers within the tasks that specified the host IPC mode on the same container
    instance share the same IPC resources with the host Amazon EC2 instance. If task is specified, all containers within
    the specified task share the same IPC resources. If none is specified, then IPC resources within the containers of a
    task are private and not shared with other containers in a task or on the container instance. If no value is
    specified, then the IPC resource na"""

    proxy_configuration: Optional[ProxyConfiguration] = Field(default=UNSET, alias="proxyConfiguration")
    registered_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="registeredAt")
    """The Unix timestamp for the time when the task definition was registered."""

    deregistered_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="deregisteredAt")
    """The Unix timestamp for the time when the task definition was deregistered."""

    delete_requested_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="deleteRequestedAt")
    """The Unix timestamp for the time when the task definition delete was requested."""

    registered_by: Optional[str] = Field(default=UNSET, alias="registeredBy")
    """The principal that registered the task definition."""

    ephemeral_storage: Optional[EphemeralStorage] = Field(default=UNSET, alias="ephemeralStorage")
    enable_fault_injection: Optional[bool] = Field(default=UNSET, alias="enableFaultInjection")
    """Enables fault injection and allows for fault injection requests to be accepted from the task's containers. The
    default value is false."""

    trusted_execution_configuration: Optional[TrustedExecutionConfiguration] = Field(
        default=UNSET, alias="trustedExecutionConfiguration"
    )


class TaskDefinitionDict(TypedDict):
    task_definition_arn: NotRequired[str]
    container_definitions: NotRequired[list[ContainerDefinitionDict]]
    family: NotRequired[str]
    task_role_arn: NotRequired[str]
    execution_role_arn: NotRequired[str]
    network_mode: NotRequired[NetworkModeOrStr]
    revision: NotRequired[int]
    volumes: NotRequired[list[VolumeDict]]
    status: NotRequired[StatusAmazonEc2ContainerServiceTaskDefinitionsApiOrStr]
    requires_attributes: NotRequired[list[AttributeDict]]
    placement_constraints: NotRequired[list[TaskDefinitionPlacementConstraintDict]]
    compatibilities: NotRequired[list[CompatibilityOrStr]]
    runtime_platform: NotRequired[RuntimePlatformDict]
    requires_compatibilities: NotRequired[list[RequiresCompatibilityOrStr]]
    cpu: NotRequired[str]
    memory: NotRequired[str]
    inference_accelerators: NotRequired[list[InferenceAcceleratorDict]]
    pid_mode: NotRequired[PidModeAmazonEc2ContainerServiceTaskDefinitionsApiOrStr]
    ipc_mode: NotRequired[IpcModeAmazonEc2ContainerServiceTaskDefinitionsApiOrStr]
    proxy_configuration: NotRequired[ProxyConfigurationDict]
    registered_at: NotRequired[RFC3339DateTime]
    deregistered_at: NotRequired[RFC3339DateTime]
    delete_requested_at: NotRequired[RFC3339DateTime]
    registered_by: NotRequired[str]
    ephemeral_storage: NotRequired[EphemeralStorageDict]
    enable_fault_injection: NotRequired[bool]
    trusted_execution_configuration: NotRequired[TrustedExecutionConfigurationDict]
