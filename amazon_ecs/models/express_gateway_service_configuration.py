from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.cpu_architecture_express_gateway_service_configuration import (
    CpuArchitectureExpressGatewayServiceConfigurationOrStr,
)
from .express_gateway_container import ExpressGatewayContainer, ExpressGatewayContainerDict
from .express_gateway_scaling_target import ExpressGatewayScalingTarget, ExpressGatewayScalingTargetDict
from .express_gateway_service_network_configuration import (
    ExpressGatewayServiceNetworkConfiguration,
    ExpressGatewayServiceNetworkConfigurationDict,
)
from .ingress_path_summary import IngressPathSummary, IngressPathSummaryDict


class ExpressGatewayServiceConfiguration(SdkBaseModel):
    service_revision_arn: Optional[str] = Field(default=UNSET, alias="serviceRevisionArn")
    """The ARN of the service revision."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """The ARN of the task execution role for the service revision."""

    task_role_arn: Optional[str] = Field(default=UNSET, alias="taskRoleArn")
    """The ARN of the task role for the service revision."""

    task_definition_arn: Optional[str] = Field(default=UNSET, alias="taskDefinitionArn")
    """The ARN of the task definition used by this service revision. This is present for all Express services and
    reflects the task definition in use, whether managed by Amazon ECS or provided by the customer."""

    cpu: Optional[str] = UNSET
    """The CPU allocation for tasks in this service revision."""

    memory: Optional[str] = UNSET
    """The memory allocation for tasks in this service revision."""

    cpu_architecture: Optional[CpuArchitectureExpressGatewayServiceConfigurationOrStr] = Field(
        default=UNSET, alias="cpuArchitecture"
    )
    """The CPU architecture that the task runs on. Valid values: X86_64 - The x86 64-bit architecture. ARM64 - The
    64-bit ARM architecture. Different service revisions can report different architectures. This value isn't returned
    when the service uses a customer-provided task definition that doesn't specify a CPU architecture."""

    network_configuration: Optional[ExpressGatewayServiceNetworkConfiguration] = Field(
        default=UNSET, alias="networkConfiguration"
    )
    health_check_path: Optional[str] = Field(default=UNSET, alias="healthCheckPath")
    """The health check path for this service revision."""

    primary_container: Optional[ExpressGatewayContainer] = Field(default=UNSET, alias="primaryContainer")
    scaling_target: Optional[ExpressGatewayScalingTarget] = Field(default=UNSET, alias="scalingTarget")
    ingress_paths: Optional[list[IngressPathSummary]] = Field(default=UNSET, alias="ingressPaths")
    """The entry point into this service revision."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The Unix timestamp for when this service revision was created."""


class ExpressGatewayServiceConfigurationDict(TypedDict):
    service_revision_arn: NotRequired[str]
    execution_role_arn: NotRequired[str]
    task_role_arn: NotRequired[str]
    task_definition_arn: NotRequired[str]
    cpu: NotRequired[str]
    memory: NotRequired[str]
    cpu_architecture: NotRequired[CpuArchitectureExpressGatewayServiceConfigurationOrStr]
    network_configuration: NotRequired[ExpressGatewayServiceNetworkConfigurationDict]
    health_check_path: NotRequired[str]
    primary_container: NotRequired[ExpressGatewayContainerDict]
    scaling_target: NotRequired[ExpressGatewayScalingTargetDict]
    ingress_paths: NotRequired[list[IngressPathSummaryDict]]
    created_at: NotRequired[RFC3339DateTime]
