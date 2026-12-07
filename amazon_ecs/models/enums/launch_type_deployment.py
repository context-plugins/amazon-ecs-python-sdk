from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LaunchTypeDeployment(str, Enum):
    """The launch type the tasks in the service are using. For more information, see Amazon ECS Launch Types in the
    Amazon Elastic Container Service Developer Guide."""

    EC2 = "EC2"
    FARGATE = "FARGATE"
    EXTERNAL = "EXTERNAL"
    MANAGED_INSTANCES = "MANAGED_INSTANCES"

    __str__ = str.__str__


LaunchTypeDeploymentOrStr: TypeAlias = Annotated[LaunchTypeDeployment | str, open_enum_validator(LaunchTypeDeployment)]
