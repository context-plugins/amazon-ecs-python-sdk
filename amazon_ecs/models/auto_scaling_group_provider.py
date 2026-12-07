from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.managed_draining import ManagedDrainingOrStr
from .enums.managed_termination_protection import ManagedTerminationProtectionOrStr
from .managed_scaling import ManagedScaling, ManagedScalingDict


class AutoScalingGroupProvider(SdkBaseModel):
    auto_scaling_group_arn: str = Field(alias="autoScalingGroupArn")
    """The Amazon Resource Name (ARN) that identifies the Auto Scaling group, or the Auto Scaling group name."""

    managed_scaling: Optional[ManagedScaling] = Field(default=UNSET, alias="managedScaling")
    managed_termination_protection: Optional[ManagedTerminationProtectionOrStr] = Field(
        default=UNSET, alias="managedTerminationProtection"
    )
    """The managed termination protection setting to use for the Auto Scaling group capacity provider. This determines
    whether the Auto Scaling group has managed termination protection. The default is off. When using managed
    termination protection, managed scaling must also be used otherwise managed termination protection doesn't work.
    When managed termination protection is on, Amazon ECS prevents the Amazon EC2 instances in an Auto Scaling group
    that contain tasks from being terminated during a scale-in action. The Auto Scaling group and each instance in the
    Auto Scaling group must have instance pro"""

    managed_draining: Optional[ManagedDrainingOrStr] = Field(default=UNSET, alias="managedDraining")
    """The managed draining option for the Auto Scaling group capacity provider. When you enable this, Amazon ECS
    manages and gracefully drains the EC2 container instances that are in the Auto Scaling group capacity provider."""


class AutoScalingGroupProviderDict(TypedDict):
    auto_scaling_group_arn: str
    managed_scaling: NotRequired[ManagedScalingDict]
    managed_termination_protection: NotRequired[ManagedTerminationProtectionOrStr]
    managed_draining: NotRequired[ManagedDrainingOrStr]
