from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .express_gateway_service_configuration import (
    ExpressGatewayServiceConfiguration,
    ExpressGatewayServiceConfigurationDict,
)
from .express_gateway_service_status import ExpressGatewayServiceStatus, ExpressGatewayServiceStatusDict


class UpdatedExpressGatewayService(SdkBaseModel):
    service_arn: Optional[str] = Field(default=UNSET, alias="serviceArn")
    """The ARN of the Express service that is being updated."""

    cluster: Optional[str] = UNSET
    """The cluster associated with the Express service that is being updated."""

    service_name: Optional[str] = Field(default=UNSET, alias="serviceName")
    """The name of the Express service that is being updated."""

    status: Optional[ExpressGatewayServiceStatus] = UNSET
    target_configuration: Optional[ExpressGatewayServiceConfiguration] = Field(
        default=UNSET, alias="targetConfiguration"
    )
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The Unix timestamp for when the Express service that is being updated was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The Unix timestamp for when the Express service that is being updated was most recently updated."""


class UpdatedExpressGatewayServiceDict(TypedDict):
    service_arn: NotRequired[str]
    cluster: NotRequired[str]
    service_name: NotRequired[str]
    status: NotRequired[ExpressGatewayServiceStatusDict]
    target_configuration: NotRequired[ExpressGatewayServiceConfigurationDict]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
