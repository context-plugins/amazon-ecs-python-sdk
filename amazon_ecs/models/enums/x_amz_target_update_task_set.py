from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateTaskSet(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_TASK_SET = "AmazonEC2ContainerServiceV20141113.UpdateTaskSet"

    __str__ = str.__str__


XAmzTargetUpdateTaskSetOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateTaskSet | str, open_enum_validator(XAmzTargetUpdateTaskSet)
]
