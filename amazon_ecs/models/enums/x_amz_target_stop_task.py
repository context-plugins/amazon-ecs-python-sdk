from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopTask(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_STOP_TASK = "AmazonEC2ContainerServiceV20141113.StopTask"

    __str__ = str.__str__


XAmzTargetStopTaskOrStr: TypeAlias = Annotated[XAmzTargetStopTask | str, open_enum_validator(XAmzTargetStopTask)]
