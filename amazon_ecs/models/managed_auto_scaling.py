from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .managed_application_auto_scaling_policy import (
    ManagedApplicationAutoScalingPolicy,
    ManagedApplicationAutoScalingPolicyDict,
)
from .managed_scalable_target import ManagedScalableTarget, ManagedScalableTargetDict


class ManagedAutoScaling(SdkBaseModel):
    scalable_target: Optional[ManagedScalableTarget] = Field(default=UNSET, alias="scalableTarget")
    application_auto_scaling_policies: Optional[list[ManagedApplicationAutoScalingPolicy]] = Field(
        default=UNSET, alias="applicationAutoScalingPolicies"
    )
    """The policy used for auto scaling."""


class ManagedAutoScalingDict(TypedDict):
    scalable_target: NotRequired[ManagedScalableTargetDict]
    application_auto_scaling_policies: NotRequired[list[ManagedApplicationAutoScalingPolicyDict]]
