from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoScalingMetric(str, Enum):
    """The metric used for auto-scaling decisions. The default metric used for an Express service is CPUUtilization."""

    AVERAGE_CPU = "AVERAGE_CPU"
    AVERAGE_MEMORY = "AVERAGE_MEMORY"
    REQUEST_COUNT_PER_TARGET = "REQUEST_COUNT_PER_TARGET"

    __str__ = str.__str__


AutoScalingMetricOrStr: TypeAlias = Annotated[AutoScalingMetric | str, open_enum_validator(AutoScalingMetric)]
