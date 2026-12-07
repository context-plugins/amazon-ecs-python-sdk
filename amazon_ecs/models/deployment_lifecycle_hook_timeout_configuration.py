from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action import ActionOrStr


class DeploymentLifecycleHookTimeoutConfiguration(SdkBaseModel):
    timeout_in_minutes: Optional[int] = Field(default=UNSET, alias="timeoutInMinutes")
    """The number of minutes Amazon ECS waits for the lifecycle hook to complete before taking the timeout action.
    Default: 1440 (24 hours)"""

    action: Optional[ActionOrStr] = UNSET
    """The action Amazon ECS takes when the lifecycle hook times out. Valid values are: CONTINUE - Proceeds the
    deployment to the next lifecycle stage. ROLLBACK - Rolls back the deployment to the previous service revision.
    Default: ROLLBACK"""


class DeploymentLifecycleHookTimeoutConfigurationDict(TypedDict):
    timeout_in_minutes: NotRequired[int]
    action: NotRequired[ActionOrStr]
