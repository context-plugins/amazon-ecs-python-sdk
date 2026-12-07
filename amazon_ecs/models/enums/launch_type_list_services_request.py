from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LaunchTypeListServicesRequest(str, Enum):
    """The launch type to use when filtering the ListServices results."""

    EC2 = "EC2"
    FARGATE = "FARGATE"
    EXTERNAL = "EXTERNAL"
    MANAGED_INSTANCES = "MANAGED_INSTANCES"

    __str__ = str.__str__


LaunchTypeListServicesRequestOrStr: TypeAlias = Annotated[
    LaunchTypeListServicesRequest | str, open_enum_validator(LaunchTypeListServicesRequest)
]
