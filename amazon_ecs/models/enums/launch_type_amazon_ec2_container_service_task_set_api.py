from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LaunchTypeAmazonEc2ContainerServiceTaskSetApi(str, Enum):
    """The launch type that new tasks in the task set uses. For more information, see Amazon ECS launch types in the
    Amazon Elastic Container Service Developer Guide. If a launchType is specified, the capacityProviderStrategy
    parameter must be omitted."""

    EC2 = "EC2"
    FARGATE = "FARGATE"
    EXTERNAL = "EXTERNAL"
    MANAGED_INSTANCES = "MANAGED_INSTANCES"

    __str__ = str.__str__


LaunchTypeAmazonEc2ContainerServiceTaskSetApiOrStr: TypeAlias = Annotated[
    LaunchTypeAmazonEc2ContainerServiceTaskSetApi | str,
    open_enum_validator(LaunchTypeAmazonEc2ContainerServiceTaskSetApi),
]
