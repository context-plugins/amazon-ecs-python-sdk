from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.propagate_tags_update_gateway_request import PropagateTagsUpdateGatewayRequestOrStr
from .update_gateway_configuration import UpdateGatewayConfiguration, UpdateGatewayConfigurationDict


class UpdateGatewayRequest(SdkBaseModel):
    gateway: str
    """The name or Amazon Resource Name (ARN) of the gateway to update."""

    infrastructure_role_arn: Optional[str] = Field(default=UNSET, alias="infrastructureRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that the gateway assumes to manage infrastructure on your
    behalf."""

    deletion_protection: Optional[bool] = Field(default=UNSET, alias="deletionProtection")
    """Specifies whether to enable deletion protection for the gateway. When enabled, the gateway can't be deleted."""

    configuration: Optional[UpdateGatewayConfiguration] = UNSET
    """Exactly one member is set."""

    propagate_tags: Optional[PropagateTagsUpdateGatewayRequestOrStr] = Field(default=UNSET, alias="propagateTags")
    """Specifies whether to propagate the tags from the gateway to the infrastructure that the gateway manages. If you
    don't specify a value, the gateway's existing setting is unchanged."""


class UpdateGatewayRequestDict(TypedDict):
    gateway: str
    infrastructure_role_arn: NotRequired[str]
    deletion_protection: NotRequired[bool]
    configuration: NotRequired[UpdateGatewayConfigurationDict]
    propagate_tags: NotRequired[PropagateTagsUpdateGatewayRequestOrStr]
