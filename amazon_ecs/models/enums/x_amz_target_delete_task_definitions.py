from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteTaskDefinitions(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_TASK_DEFINITIONS = "AmazonEC2ContainerServiceV20141113.DeleteTaskDefinitions"

    __str__ = str.__str__


XAmzTargetDeleteTaskDefinitionsOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteTaskDefinitions | str, open_enum_validator(XAmzTargetDeleteTaskDefinitions)
]
