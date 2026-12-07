from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.cpu_architecture_update_express_gateway_service_request import (
    CpuArchitectureUpdateExpressGatewayServiceRequestOrStr,
)
from .express_gateway_container import ExpressGatewayContainer, ExpressGatewayContainerDict
from .express_gateway_scaling_target import ExpressGatewayScalingTarget, ExpressGatewayScalingTargetDict
from .express_gateway_service_network_configuration import (
    ExpressGatewayServiceNetworkConfiguration,
    ExpressGatewayServiceNetworkConfigurationDict,
)


class UpdateExpressGatewayServiceRequest(SdkBaseModel):
    service_arn: str = Field(alias="serviceArn")
    """The Amazon Resource Name (ARN) of the Express service to update."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """The Amazon Resource Name (ARN) of the task execution role for the Express service."""

    health_check_path: Optional[str] = Field(default=UNSET, alias="healthCheckPath")
    """The path on the container for Application Load Balancer health checks."""

    primary_container: Optional[ExpressGatewayContainer] = Field(default=UNSET, alias="primaryContainer")
    task_role_arn: Optional[str] = Field(default=UNSET, alias="taskRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role for containers in this task."""

    network_configuration: Optional[ExpressGatewayServiceNetworkConfiguration] = Field(
        default=UNSET, alias="networkConfiguration"
    )
    cpu: Optional[str] = UNSET
    """The number of CPU units used by the task."""

    memory: Optional[str] = UNSET
    """The amount of memory (in MiB) used by the task."""

    cpu_architecture: Optional[CpuArchitectureUpdateExpressGatewayServiceRequestOrStr] = Field(
        default=UNSET, alias="cpuArchitecture"
    )
    """The CPU architecture that the task runs on. If you don't specify a value, the service keeps its current
    architecture. Valid values: X86_64 - The x86 64-bit architecture. ARM64 - The 64-bit ARM architecture. Changing the
    architecture starts a new deployment that replaces the running tasks. Ensure that the container image you specify
    supports the architecture you choose. The operating system family for an Express service is always LINUX. You can't
    specify cpuArchitecture together with taskDefinitionArn."""

    scaling_target: Optional[ExpressGatewayScalingTarget] = Field(default=UNSET, alias="scalingTarget")
    task_definition_arn: Optional[str] = Field(default=UNSET, alias="taskDefinitionArn")
    """The Amazon Resource Name (ARN) of a task definition to use to update the Express Gateway service. This allows you
    to manage your own task definition, giving you more control over the service configuration such as adding sidecar
    containers. The task definition must have a container named Main with a single TCP port mapping that includes a
    container port and port name. The task definition must also have FARGATE compatibility. If you provide a task
    definition ARN, you cannot also specify primaryContainer, executionRoleArn, taskRoleArn, cpu, memory, or
    cpuArchitecture."""


class UpdateExpressGatewayServiceRequestDict(TypedDict):
    service_arn: str
    execution_role_arn: NotRequired[str]
    health_check_path: NotRequired[str]
    primary_container: NotRequired[ExpressGatewayContainerDict]
    task_role_arn: NotRequired[str]
    network_configuration: NotRequired[ExpressGatewayServiceNetworkConfigurationDict]
    cpu: NotRequired[str]
    memory: NotRequired[str]
    cpu_architecture: NotRequired[CpuArchitectureUpdateExpressGatewayServiceRequestOrStr]
    scaling_target: NotRequired[ExpressGatewayScalingTargetDict]
    task_definition_arn: NotRequired[str]
