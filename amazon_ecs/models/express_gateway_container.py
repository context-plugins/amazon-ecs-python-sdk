from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .express_gateway_repository_credentials import (
    ExpressGatewayRepositoryCredentials,
    ExpressGatewayRepositoryCredentialsDict,
)
from .express_gateway_service_aws_logs_configuration import (
    ExpressGatewayServiceAwsLogsConfiguration,
    ExpressGatewayServiceAwsLogsConfigurationDict,
)
from .key_value_pair import KeyValuePair, KeyValuePairDict
from .secret import Secret, SecretDict


class ExpressGatewayContainer(SdkBaseModel):
    image: str
    """The image used to start a container. This string is passed directly to the Docker daemon. Images in the Docker
    Hub registry are available by default. Other repositories are specified with either repository-url/image:tag or
    repository-url/image@digest. For Express services, the image typically contains a web application that listens on
    the specified container port. The image can be stored in Amazon ECR, Docker Hub, or any other container registry
    accessible to your execution role."""

    container_port: Optional[int] = Field(default=UNSET, alias="containerPort")
    """The port number on the container that receives traffic from the load balancer. Default is 80."""

    aws_logs_configuration: Optional[ExpressGatewayServiceAwsLogsConfiguration] = Field(
        default=UNSET, alias="awsLogsConfiguration"
    )
    repository_credentials: Optional[ExpressGatewayRepositoryCredentials] = Field(
        default=UNSET, alias="repositoryCredentials"
    )
    command: Optional[list[str]] = UNSET
    """The command that is passed to the container."""

    environment: Optional[list[KeyValuePair]] = UNSET
    """The environment variables to pass to the container."""

    secrets: Optional[list[Secret]] = UNSET
    """The secrets to pass to the container."""


class ExpressGatewayContainerDict(TypedDict):
    image: str
    container_port: NotRequired[int]
    aws_logs_configuration: NotRequired[ExpressGatewayServiceAwsLogsConfigurationDict]
    repository_credentials: NotRequired[ExpressGatewayRepositoryCredentialsDict]
    command: NotRequired[list[str]]
    environment: NotRequired[list[KeyValuePairDict]]
    secrets: NotRequired[list[SecretDict]]
