from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .describe_gateway_configuration import DescribeGatewayConfiguration, DescribeGatewayConfigurationDict
from .enums.access_type_amazon_ec2_container_service_gateway_api import (
    AccessTypeAmazonEc2ContainerServiceGatewayApiOrStr,
)
from .enums.propagate_tags_gateway import PropagateTagsGatewayOrStr
from .enums.status_updateinprogress import StatusUpdateinprogressOrStr
from .gateway_resource_failure import GatewayResourceFailure, GatewayResourceFailureDict
from .tag_model import TagModel, TagModelDict


class Gateway(SdkBaseModel):
    gateway_arn: Optional[str] = Field(default=UNSET, alias="gatewayArn")
    """The Amazon Resource Name (ARN) of the gateway."""

    name: Optional[str] = UNSET
    """The name of the gateway."""

    status: Optional[StatusUpdateinprogressOrStr] = UNSET
    """The status of the gateway."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """A human-readable explanation of the current status. This value is populated when the gateway is in a failure
    state, such as UPDATE_FAILED."""

    failures: Optional[list[GatewayResourceFailure]] = UNSET
    """The per-resource failure details for asynchronous gateway processes, such as an UpdateGateway operation that
    couldn't update every load balancer."""

    infrastructure_role_arn: Optional[str] = Field(default=UNSET, alias="infrastructureRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that the gateway uses to manage infrastructure on your behalf."""

    deletion_protection: Optional[bool] = Field(default=UNSET, alias="deletionProtection")
    """Specifies whether deletion protection is enabled for the gateway."""

    configuration: Optional[DescribeGatewayConfiguration] = UNSET
    """Exactly one member is set."""

    access_type: Optional[AccessTypeAmazonEc2ContainerServiceGatewayApiOrStr] = Field(default=UNSET, alias="accessType")
    """Specifies whether the gateway is publicly accessible (PUBLIC) or private (PRIVATE). The gateway derives this
    value from its scheme when you create the gateway, and the value is immutable."""

    propagate_tags: Optional[PropagateTagsGatewayOrStr] = Field(default=UNSET, alias="propagateTags")
    """Specifies whether the gateway propagates its tags to the infrastructure it manages."""

    tags: Optional[list[TagModel]] = UNSET
    """The metadata applied to the gateway. Each tag consists of a key and an optional value."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The Unix timestamp for the time when the gateway was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The Unix timestamp for the time when the gateway was last updated."""


class GatewayDict(TypedDict):
    gateway_arn: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[StatusUpdateinprogressOrStr]
    status_reason: NotRequired[str]
    failures: NotRequired[list[GatewayResourceFailureDict]]
    infrastructure_role_arn: NotRequired[str]
    deletion_protection: NotRequired[bool]
    configuration: NotRequired[DescribeGatewayConfigurationDict]
    access_type: NotRequired[AccessTypeAmazonEc2ContainerServiceGatewayApiOrStr]
    propagate_tags: NotRequired[PropagateTagsGatewayOrStr]
    tags: NotRequired[list[TagModelDict]]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
