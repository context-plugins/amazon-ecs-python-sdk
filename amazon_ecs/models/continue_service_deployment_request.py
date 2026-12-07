from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_amazon_ec2_container_service_operations_api import ActionAmazonEc2ContainerServiceOperationsApiOrStr


class ContinueServiceDeploymentRequest(SdkBaseModel):
    service_deployment_arn: str = Field(alias="serviceDeploymentArn")
    """The ARN of the service deployment to continue or roll back."""

    hook_id: str = Field(alias="hookId")
    """The ID of the paused lifecycle hook to act on. You can find the hookId by calling DescribeServiceDeployments and
    inspecting the lifecycleHookDetails field of the service deployment."""

    action: Optional[ActionAmazonEc2ContainerServiceOperationsApiOrStr] = UNSET
    """The action to take on the paused lifecycle hook. Valid values are: CONTINUE - Proceeds the deployment to the next
    lifecycle stage. ROLLBACK - Rolls back the deployment to the previous service revision. If no value is specified,
    the default action is CONTINUE."""


class ContinueServiceDeploymentRequestDict(TypedDict):
    service_deployment_arn: str
    hook_id: str
    action: NotRequired[ActionAmazonEc2ContainerServiceOperationsApiOrStr]
