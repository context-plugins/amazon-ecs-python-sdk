from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InfrastructureOptimization(SdkBaseModel):
    scale_in_after: Optional[int] = Field(default=UNSET, alias="scaleInAfter")
    """This parameter defines the number of seconds Amazon ECS Managed Instances waits before optimizing EC2 instances
    that have become idle or underutilized. A longer delay increases the likelihood of placing new tasks on idle or
    underutilized instances instances, reducing startup time. A shorter delay helps reduce infrastructure costs by
    optimizing idle or underutilized instances,instances more quickly. Valid values are: null - Uses the default
    optimization behavior. -1 - Disables automatic infrastructure optimization. A value between 0 and 3600 (inclusive) -
    Specifies the number of seconds to wait"""


class InfrastructureOptimizationDict(TypedDict):
    scale_in_after: NotRequired[int]
