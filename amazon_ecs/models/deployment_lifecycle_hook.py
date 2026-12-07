from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deployment_lifecycle_hook_timeout_configuration import (
    DeploymentLifecycleHookTimeoutConfiguration,
    DeploymentLifecycleHookTimeoutConfigurationDict,
)
from .enums.lifecycle_stage import LifecycleStageOrStr
from .enums.target_type import TargetTypeOrStr


class DeploymentLifecycleHook(SdkBaseModel):
    target_type: Optional[TargetTypeOrStr] = Field(default=UNSET, alias="targetType")
    """The type of action the lifecycle hook performs. Valid values are: AWS_LAMBDA - Invokes a Lambda function at the
    specified lifecycle stage. This is the default value. PAUSE - Pauses the deployment at the specified lifecycle stage
    until you call ContinueServiceDeployment to continue or roll back. This field is optional. If not specified, the
    default value is AWS_LAMBDA."""

    hook_target_arn: Optional[str] = Field(default=UNSET, alias="hookTargetArn")
    """The Amazon Resource Name (ARN) of the hook target. For AWS_LAMBDA hooks, this is the Lambda function ARN. This
    field is not applicable for PAUSE hooks. You must provide this parameter when configuring an AWS_LAMBDA lifecycle
    hook."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role that grants Amazon ECS permission to call Lambda functions on your
    behalf. For more information, see Permissions required for Lambda functions in Amazon ECS blue/green deployments in
    the Amazon Elastic Container Service Developer Guide."""

    lifecycle_stages: Optional[list[LifecycleStageOrStr]] = Field(default=UNSET, alias="lifecycleStages")
    """The lifecycle stages at which to run the hook. Choose from these valid values: RECONCILE_SERVICE The
    reconciliation stage that only happens when you start a new service deployment with more than 1 service revision in
    an ACTIVE state. You can use a lifecycle hook for this stage. PRE_SCALE_UP The green service revision has not
    started. The blue service revision is handling 100% of the production traffic. There is no test traffic. You can use
    a lifecycle hook for this stage. POST_SCALE_UP The green service revision has started. The blue service revision is
    handling 100% of the production traffic."""

    hook_details: Optional[dict[str, Any]] = Field(default=UNSET, alias="hookDetails")
    """Use this field to specify custom parameters that Amazon ECS passes to your Lambda function on each invocation.
    This field is not used for PAUSE hooks."""

    timeout_configuration: Optional[DeploymentLifecycleHookTimeoutConfiguration] = Field(
        default=UNSET, alias="timeoutConfiguration"
    )


class DeploymentLifecycleHookDict(TypedDict):
    target_type: NotRequired[TargetTypeOrStr]
    hook_target_arn: NotRequired[str]
    role_arn: NotRequired[str]
    lifecycle_stages: NotRequired[list[LifecycleStageOrStr]]
    hook_details: NotRequired[dict[str, Any]]
    timeout_configuration: NotRequired[DeploymentLifecycleHookTimeoutConfigurationDict]
