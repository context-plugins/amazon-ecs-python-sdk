from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.propagate_tags_amazon_ec2_container_service_gateway_api import (
    PropagateTagsAmazonEc2ContainerServiceGatewayApiOrStr,
)
from .gateway_configuration import GatewayConfiguration, GatewayConfigurationDict
from .tag_model import TagModel, TagModelDict


class CreateGatewayRequest(SdkBaseModel):
    name: str
    """The name for the gateway. The name must be unique within your account and can be up to 255 characters."""

    infrastructure_role_arn: str = Field(alias="infrastructureRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that the gateway assumes to create and manage infrastructure on
    your behalf."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one
    time. If this token matches a previous request, the service ignores the request, but does not return an error."""

    deletion_protection: Optional[bool] = Field(default=UNSET, alias="deletionProtection")
    """Specifies whether to enable deletion protection for the gateway. When enabled, the gateway can't be deleted, and
    the gateway propagates this setting to the load balancers it manages. The default is true."""

    configuration: GatewayConfiguration
    """Exactly one member is set."""

    tags: Optional[list[TagModel]] = UNSET
    """The metadata that you apply to the gateway to help you categorize and organize it. Each tag consists of a key and
    an optional value. Depending on propagateTags, these tags can be applied to the infrastructure the gateway
    manages."""

    propagate_tags: Optional[PropagateTagsAmazonEc2ContainerServiceGatewayApiOrStr] = Field(
        default=UNSET, alias="propagateTags"
    )
    """Specifies whether to propagate the tags from the gateway to the infrastructure that the gateway manages. The
    default is GATEWAY."""


class CreateGatewayRequestDict(TypedDict):
    name: str
    infrastructure_role_arn: str
    client_token: NotRequired[str]
    deletion_protection: NotRequired[bool]
    configuration: GatewayConfigurationDict
    tags: NotRequired[list[TagModelDict]]
    propagate_tags: NotRequired[PropagateTagsAmazonEc2ContainerServiceGatewayApiOrStr]
