from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LaunchTypeAmazonEc2ContainerServiceTasksApi(str, Enum):
    """The infrastructure where your task runs on. For more information, see Amazon ECS launch types in the Amazon
    Elastic Container Service Developer Guide."""

    EC2 = "EC2"
    FARGATE = "FARGATE"
    EXTERNAL = "EXTERNAL"
    MANAGED_INSTANCES = "MANAGED_INSTANCES"

    __str__ = str.__str__


LaunchTypeAmazonEc2ContainerServiceTasksApiOrStr: TypeAlias = Annotated[
    LaunchTypeAmazonEc2ContainerServiceTasksApi | str, open_enum_validator(LaunchTypeAmazonEc2ContainerServiceTasksApi)
]
