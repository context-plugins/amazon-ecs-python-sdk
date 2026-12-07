from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .express_gateway_service_configuration import (
    ExpressGatewayServiceConfiguration,
    ExpressGatewayServiceConfigurationDict,
)
from .express_gateway_service_status import ExpressGatewayServiceStatus, ExpressGatewayServiceStatusDict
from .tag_model import TagModel, TagModelDict


class EcsExpressGatewayService(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The short name or full ARN of the cluster that hosts the Express service."""

    service_name: Optional[str] = Field(default=UNSET, alias="serviceName")
    """The name of the Express service."""

    service_arn: Optional[str] = Field(default=UNSET, alias="serviceArn")
    """The ARN that identifies the Express service."""

    infrastructure_role_arn: Optional[str] = Field(default=UNSET, alias="infrastructureRoleArn")
    """The ARN of the infrastructure role that manages Amazon Web Services resources for the Express service."""

    status: Optional[ExpressGatewayServiceStatus] = UNSET
    current_deployment: Optional[str] = Field(default=UNSET, alias="currentDeployment")
    """The current deployment configuration for the Express service."""

    active_configurations: Optional[list[ExpressGatewayServiceConfiguration]] = Field(
        default=UNSET, alias="activeConfigurations"
    )
    """The list of active service configurations for the Express service."""

    tags: Optional[list[TagModel]] = UNSET
    """The metadata applied to the Express service."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The Unix timestamp for when the Express service was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The Unix timestamp for when the Express service was last updated."""


class EcsExpressGatewayServiceDict(TypedDict):
    cluster: NotRequired[str]
    service_name: NotRequired[str]
    service_arn: NotRequired[str]
    infrastructure_role_arn: NotRequired[str]
    status: NotRequired[ExpressGatewayServiceStatusDict]
    current_deployment: NotRequired[str]
    active_configurations: NotRequired[list[ExpressGatewayServiceConfigurationDict]]
    tags: NotRequired[list[TagModelDict]]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
