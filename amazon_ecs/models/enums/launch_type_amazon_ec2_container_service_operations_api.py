from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LaunchTypeAmazonEc2ContainerServiceOperationsApi(str, Enum):
    """The launch type the service revision uses."""

    EC2 = "EC2"
    FARGATE = "FARGATE"
    EXTERNAL = "EXTERNAL"
    MANAGED_INSTANCES = "MANAGED_INSTANCES"

    __str__ = str.__str__


LaunchTypeAmazonEc2ContainerServiceOperationsApiOrStr: TypeAlias = Annotated[
    LaunchTypeAmazonEc2ContainerServiceOperationsApi | str,
    open_enum_validator(LaunchTypeAmazonEc2ContainerServiceOperationsApi),
]
