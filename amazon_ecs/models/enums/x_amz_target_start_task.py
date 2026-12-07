from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartTask(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_START_TASK = "AmazonEC2ContainerServiceV20141113.StartTask"

    __str__ = str.__str__


XAmzTargetStartTaskOrStr: TypeAlias = Annotated[XAmzTargetStartTask | str, open_enum_validator(XAmzTargetStartTask)]
