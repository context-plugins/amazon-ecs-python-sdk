from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Monitoring(str, Enum):
    """CloudWatch provides two categories of monitoring: basic monitoring and detailed monitoring. By default, your
    managed instance is configured for basic monitoring. You can optionally enable detailed monitoring to help you more
    quickly identify and act on operational issues. You can enable or turn off detailed monitoring at launch or when the
    managed instance is running or stopped. For more information, see Detailed monitoring for Amazon ECS Managed
    Instances in the Amazon ECS Developer Guide."""

    BASIC = "BASIC"
    DETAILED = "DETAILED"

    __str__ = str.__str__


MonitoringOrStr: TypeAlias = Annotated[Monitoring | str, open_enum_validator(Monitoring)]
