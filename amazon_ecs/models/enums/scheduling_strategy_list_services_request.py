from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SchedulingStrategyListServicesRequest(str, Enum):
    """The scheduling strategy to use when filtering the ListServices results."""

    REPLICA = "REPLICA"
    DAEMON = "DAEMON"

    __str__ = str.__str__


SchedulingStrategyListServicesRequestOrStr: TypeAlias = Annotated[
    SchedulingStrategyListServicesRequest | str, open_enum_validator(SchedulingStrategyListServicesRequest)
]
