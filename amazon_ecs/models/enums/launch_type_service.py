from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LaunchTypeService(str, Enum):
    """The launch type the service is using. When using the DescribeServices API, this field is omitted if the service
    was created using a capacity provider strategy."""

    EC2 = "EC2"
    FARGATE = "FARGATE"
    EXTERNAL = "EXTERNAL"
    MANAGED_INSTANCES = "MANAGED_INSTANCES"

    __str__ = str.__str__


LaunchTypeServiceOrStr: TypeAlias = Annotated[LaunchTypeService | str, open_enum_validator(LaunchTypeService)]
