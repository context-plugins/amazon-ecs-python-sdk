from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StabilityStatus(str, Enum):
    """The stability status. This indicates whether the task set has reached a steady state. If the following conditions
    are met, the task set are in STEADY_STATE: The task runningCount is equal to the computedDesiredCount. The
    pendingCount is 0. There are no tasks that are running on container instances in the DRAINING status. All tasks are
    reporting a healthy status from the load balancers, service discovery, and container health checks. If any of those
    conditions aren't met, the stability status returns STABILIZING."""

    STEADY_STATE = "STEADY_STATE"
    STABILIZING = "STABILIZING"

    __str__ = str.__str__


StabilityStatusOrStr: TypeAlias = Annotated[StabilityStatus | str, open_enum_validator(StabilityStatus)]
