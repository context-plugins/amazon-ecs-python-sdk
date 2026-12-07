from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_definition import ContainerDefinition, ContainerDefinitionDict
from .enums.ipc_mode_amazon_ec2_container_service_task_definitions_api import (
    IpcModeAmazonEc2ContainerServiceTaskDefinitionsApiOrStr,
)
from .enums.network_mode import NetworkModeOrStr
from .enums.pid_mode_amazon_ec2_container_service_task_definitions_api import (
    PidModeAmazonEc2ContainerServiceTaskDefinitionsApiOrStr,
)
from .enums.requires_compatibility import RequiresCompatibilityOrStr
from .ephemeral_storage import EphemeralStorage, EphemeralStorageDict
from .inference_accelerator import InferenceAccelerator, InferenceAcceleratorDict
from .proxy_configuration import ProxyConfiguration, ProxyConfigurationDict
from .runtime_platform import RuntimePlatform, RuntimePlatformDict
from .tag_model import TagModel, TagModelDict
from .task_definition_placement_constraint import (
    TaskDefinitionPlacementConstraint,
    TaskDefinitionPlacementConstraintDict,
)
from .trusted_execution_configuration import TrustedExecutionConfiguration, TrustedExecutionConfigurationDict
from .volume import Volume, VolumeDict


class RegisterTaskDefinitionRequest(SdkBaseModel):
    family: str
    """You must specify a family for a task definition. You can use it track multiple versions of the same task
    definition. The family is used as a name for your task definition. Up to 255 letters (uppercase and lowercase),
    numbers, underscores, and hyphens are allowed."""

    task_role_arn: Optional[str] = Field(default=UNSET, alias="taskRoleArn")
    """The short name or full Amazon Resource Name (ARN) of the IAM role that containers in this task can assume. All
    containers in this task are granted the permissions that are specified in this role. For more information, see IAM
    Roles for Tasks in the Amazon Elastic Container Service Developer Guide."""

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

    container_definitions: list[ContainerDefinition] = Field(alias="containerDefinitions")
    """A list of container definitions in JSON format that describe the different containers that make up your task."""

    volumes: Optional[list[Volume]] = UNSET
    """A list of volume definitions in JSON format that containers in your task might use."""

    placement_constraints: Optional[list[TaskDefinitionPlacementConstraint]] = Field(
        default=UNSET, alias="placementConstraints"
    )
    """An array of placement constraint objects to use for the task. You can specify a maximum of 10 constraints for
    each task. This limit includes constraints in the task definition and those specified at runtime."""

    requires_compatibilities: Optional[list[RequiresCompatibilityOrStr]] = Field(
        default=UNSET, alias="requiresCompatibilities"
    )
    """The task launch type that Amazon ECS validates the task definition against. A client exception is returned if the
    task definition doesn't validate against the compatibilities specified. If no value is specified, the parameter is
    omitted from the response."""

    cpu: Optional[str] = UNSET
    """The number of CPU units used by the task. It can be expressed as an integer using CPU units (for example, 1024)
    or as a string using vCPUs (for example, 1 vCPU or 1 vcpu) in a task definition. String values are converted to an
    integer indicating the CPU units when the task definition is registered. Task-level CPU and memory parameters are
    ignored for Windows containers. We recommend specifying container-level resources for Windows containers. If you're
    using the EC2 launch type or external launch type, this field is optional. Supported values are between 128 CPU
    units (0.125 vCPUs) and 196608"""

    memory: Optional[str] = UNSET
    """The amount of memory (in MiB) used by the task. It can be expressed as an integer using MiB (for example ,1024)
    or as a string using GB (for example, 1GB or 1 GB) in a task definition. String values are converted to an integer
    indicating the MiB when the task definition is registered. Task-level CPU and memory parameters are ignored for
    Windows containers. We recommend specifying container-level resources for Windows containers. If using the EC2
    launch type, this field is optional. If using the Fargate launch type, this field is required and you must use one
    of the following values. This deter"""

    tags: Optional[list[TagModel]] = UNSET
    """The metadata that you apply to the task definition to help you categorize and organize them. Each tag consists of
    a key and an optional value. You define both of them. The following basic restrictions apply to tags: Maximum number
    of tags per resource - 50 For each resource, each tag key must be unique, and each tag key can have only one value.
    Maximum key length - 128 Unicode characters in UTF-8 Maximum value length - 256 Unicode characters in UTF-8 If your
    tagging schema is used across multiple services and resources, remember that other services may have restrictions on
    allowed characters."""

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
    inference_accelerators: Optional[list[InferenceAccelerator]] = Field(default=UNSET, alias="inferenceAccelerators")
    """The Elastic Inference accelerators to use for the containers in the task."""

    ephemeral_storage: Optional[EphemeralStorage] = Field(default=UNSET, alias="ephemeralStorage")
    runtime_platform: Optional[RuntimePlatform] = Field(default=UNSET, alias="runtimePlatform")
    enable_fault_injection: Optional[bool] = Field(default=UNSET, alias="enableFaultInjection")
    """Enables fault injection when you register your task definition and allows for fault injection requests to be
    accepted from the task's containers. The default value is false."""

    trusted_execution_configuration: Optional[TrustedExecutionConfiguration] = Field(
        default=UNSET, alias="trustedExecutionConfiguration"
    )


class RegisterTaskDefinitionRequestDict(TypedDict):
    family: str
    task_role_arn: NotRequired[str]
    execution_role_arn: NotRequired[str]
    network_mode: NotRequired[NetworkModeOrStr]
    container_definitions: list[ContainerDefinitionDict]
    volumes: NotRequired[list[VolumeDict]]
    placement_constraints: NotRequired[list[TaskDefinitionPlacementConstraintDict]]
    requires_compatibilities: NotRequired[list[RequiresCompatibilityOrStr]]
    cpu: NotRequired[str]
    memory: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    pid_mode: NotRequired[PidModeAmazonEc2ContainerServiceTaskDefinitionsApiOrStr]
    ipc_mode: NotRequired[IpcModeAmazonEc2ContainerServiceTaskDefinitionsApiOrStr]
    proxy_configuration: NotRequired[ProxyConfigurationDict]
    inference_accelerators: NotRequired[list[InferenceAcceleratorDict]]
    ephemeral_storage: NotRequired[EphemeralStorageDict]
    runtime_platform: NotRequired[RuntimePlatformDict]
    enable_fault_injection: NotRequired[bool]
    trusted_execution_configuration: NotRequired[TrustedExecutionConfigurationDict]
