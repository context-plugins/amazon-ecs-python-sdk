from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LaunchTypeListTasksRequest(str, Enum):
    """The launch type to use when filtering the ListTasks results."""

    EC2 = "EC2"
    FARGATE = "FARGATE"
    EXTERNAL = "EXTERNAL"
    MANAGED_INSTANCES = "MANAGED_INSTANCES"

    __str__ = str.__str__


LaunchTypeListTasksRequestOrStr: TypeAlias = Annotated[
    LaunchTypeListTasksRequest | str, open_enum_validator(LaunchTypeListTasksRequest)
]
