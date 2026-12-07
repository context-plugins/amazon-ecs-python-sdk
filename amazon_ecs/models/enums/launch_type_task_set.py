from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LaunchTypeTaskSet(str, Enum):
    """The launch type the tasks in the task set are using. For more information, see Amazon ECS launch types in the
    Amazon Elastic Container Service Developer Guide."""

    EC2 = "EC2"
    FARGATE = "FARGATE"
    EXTERNAL = "EXTERNAL"
    MANAGED_INSTANCES = "MANAGED_INSTANCES"

    __str__ = str.__str__


LaunchTypeTaskSetOrStr: TypeAlias = Annotated[LaunchTypeTaskSet | str, open_enum_validator(LaunchTypeTaskSet)]
