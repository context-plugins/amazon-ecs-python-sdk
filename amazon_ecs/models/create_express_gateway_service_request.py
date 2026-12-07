from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.cpu_architecture import CpuArchitectureOrStr
from .express_gateway_container import ExpressGatewayContainer, ExpressGatewayContainerDict
from .express_gateway_scaling_target import ExpressGatewayScalingTarget, ExpressGatewayScalingTargetDict
from .express_gateway_service_network_configuration import (
    ExpressGatewayServiceNetworkConfiguration,
    ExpressGatewayServiceNetworkConfigurationDict,
)
from .tag_model import TagModel, TagModelDict


class CreateExpressGatewayServiceRequest(SdkBaseModel):
    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """The Amazon Resource Name (ARN) of the task execution role that grants the Amazon ECS container agent permission
    to make Amazon Web Services API calls on your behalf. This role is required for Amazon ECS to pull container images
    from Amazon ECR, send container logs to Amazon CloudWatch Logs, and retrieve sensitive data from Amazon Web Services
    Systems Manager Parameter Store or Amazon Web Services Secrets Manager. The execution role must include the
    AmazonECSTaskExecutionRolePolicy managed policy or equivalent permissions. For Express services, this role is used
    during task startup and runtime"""

    infrastructure_role_arn: str = Field(alias="infrastructureRoleArn")
    """The Amazon Resource Name (ARN) of the infrastructure role that grants Amazon ECS permission to create and manage
    Amazon Web Services resources on your behalf for the Express service. This role is used to provision and manage
    Application Load Balancers, target groups, security groups, auto-scaling policies, and other Amazon Web Services
    infrastructure components. The infrastructure role must include permissions for Elastic Load Balancing, Application
    Auto Scaling, Amazon EC2 (for security groups), and other services required for managed infrastructure. This role is
    only used during Express serv"""

    service_name: Optional[str] = Field(default=UNSET, alias="serviceName")
    """The name of the Express service. This name must be unique within the specified cluster and can contain up to 255
    letters (uppercase and lowercase), numbers, underscores, and hyphens. The name is used to identify the service in
    the Amazon ECS console and API operations. If you don't specify a service name, Amazon ECS generates a unique name
    for the service. The service name becomes part of the service ARN and cannot be changed after the service is
    created."""

    cluster: Optional[str] = UNSET
    """The short name or full Amazon Resource Name (ARN) of the cluster on which to create the Express service. If you
    do not specify a cluster, the default cluster is assumed."""

    health_check_path: Optional[str] = Field(default=UNSET, alias="healthCheckPath")
    """The path on the container that the Application Load Balancer uses for health checks. This should be a valid HTTP
    endpoint that returns a successful response (HTTP 200) when the application is healthy. If not specified, the
    default health check path is /ping. The health check path must start with a forward slash and can include query
    parameters. Examples: /health, /api/status, /ping?format=json."""

    primary_container: Optional[ExpressGatewayContainer] = Field(default=UNSET, alias="primaryContainer")
    task_role_arn: Optional[str] = Field(default=UNSET, alias="taskRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that containers in this task can assume. This role allows your
    application code to access other Amazon Web Services services securely. The task role is different from the
    execution role. While the execution role is used by the Amazon ECS agent to set up the task, the task role is used
    by your application code running inside the container to make Amazon Web Services API calls. If your application
    doesn't need to access Amazon Web Services services, you can omit this parameter."""

    network_configuration: Optional[ExpressGatewayServiceNetworkConfiguration] = Field(
        default=UNSET, alias="networkConfiguration"
    )
    cpu: Optional[str] = UNSET
    """The number of CPU units used by the task. This parameter determines the CPU allocation for each task in the
    Express service. The default value for an Express service is 256 (.25 vCPU)."""

    memory: Optional[str] = UNSET
    """The amount of memory (in MiB) used by the task. This parameter determines the memory allocation for each task in
    the Express service. The default value for an express service is 512 MiB."""

    cpu_architecture: Optional[CpuArchitectureOrStr] = Field(default=UNSET, alias="cpuArchitecture")
    """The CPU architecture that the task runs on. If you don't specify a value, the default is X86_64. Valid values:
    X86_64 - The x86 64-bit architecture. ARM64 - The 64-bit ARM architecture. Ensure that the container image you
    specify supports the architecture you choose. The operating system family for an Express service is always LINUX.
    You can't specify cpuArchitecture together with taskDefinitionArn."""

    scaling_target: Optional[ExpressGatewayScalingTarget] = Field(default=UNSET, alias="scalingTarget")
    tags: Optional[list[TagModel]] = UNSET
    """The metadata that you apply to the Express service to help categorize and organize it. Each tag consists of a key
    and an optional value. You can apply up to 50 tags to a service."""

    task_definition_arn: Optional[str] = Field(default=UNSET, alias="taskDefinitionArn")
    """The Amazon Resource Name (ARN) of a task definition to use to create the Express Gateway service. This allows you
    to manage your own task definition, giving you more control over the service configuration such as adding sidecar
    containers. The task definition must have a container named Main with a single TCP port mapping that includes a
    container port and port name. The task definition must also have FARGATE compatibility. If you provide a task
    definition ARN, you cannot also specify primaryContainer, executionRoleArn, taskRoleArn, cpu, memory, or
    cpuArchitecture."""


class CreateExpressGatewayServiceRequestDict(TypedDict):
    execution_role_arn: NotRequired[str]
    infrastructure_role_arn: str
    service_name: NotRequired[str]
    cluster: NotRequired[str]
    health_check_path: NotRequired[str]
    primary_container: NotRequired[ExpressGatewayContainerDict]
    task_role_arn: NotRequired[str]
    network_configuration: NotRequired[ExpressGatewayServiceNetworkConfigurationDict]
    cpu: NotRequired[str]
    memory: NotRequired[str]
    cpu_architecture: NotRequired[CpuArchitectureOrStr]
    scaling_target: NotRequired[ExpressGatewayScalingTargetDict]
    tags: NotRequired[list[TagModelDict]]
    task_definition_arn: NotRequired[str]
