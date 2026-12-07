from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_ec2_container_service_service_deployment_api import (
    StatusAmazonEc2ContainerServiceServiceDeploymentApiOrStr,
)
from .enums.target_type_deployment_lifecycle_hook_detail import TargetTypeDeploymentLifecycleHookDetailOrStr
from .enums.timeout_action import TimeoutActionOrStr


class DeploymentLifecycleHookDetail(SdkBaseModel):
    hook_id: Optional[str] = Field(default=UNSET, alias="hookId")
    """The ID of the lifecycle hook. Use this value when calling ContinueServiceDeployment to continue or roll back a
    paused deployment."""

    target_type: Optional[TargetTypeDeploymentLifecycleHookDetailOrStr] = Field(default=UNSET, alias="targetType")
    """The type of action the lifecycle hook performs, such as AWS_LAMBDA or PAUSE."""

    target_arn: Optional[str] = Field(default=UNSET, alias="targetArn")
    """The Amazon Resource Name (ARN) of the hook target. For AWS_LAMBDA hooks, this is the Lambda function ARN. For
    PAUSE hooks, this field is not set."""

    status: Optional[StatusAmazonEc2ContainerServiceServiceDeploymentApiOrStr] = UNSET
    """The status of the lifecycle hook. Valid values include AWAITING_ACTION, IN_PROGRESS, SUCCEEDED, FAILED, and
    TIMED_OUT."""

    expires_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expiresAt")
    """The time when the lifecycle hook times out. If the hook has not been completed by this time, Amazon ECS takes the
    timeout action."""

    timeout_action: Optional[TimeoutActionOrStr] = Field(default=UNSET, alias="timeoutAction")
    """The action Amazon ECS takes when the lifecycle hook times out. Valid values are CONTINUE and ROLLBACK."""


class DeploymentLifecycleHookDetailDict(TypedDict):
    hook_id: NotRequired[str]
    target_type: NotRequired[TargetTypeDeploymentLifecycleHookDetailOrStr]
    target_arn: NotRequired[str]
    status: NotRequired[StatusAmazonEc2ContainerServiceServiceDeploymentApiOrStr]
    expires_at: NotRequired[RFC3339DateTime]
    timeout_action: NotRequired[TimeoutActionOrStr]
