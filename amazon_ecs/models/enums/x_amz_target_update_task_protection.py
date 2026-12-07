from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateTaskProtection(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_TASK_PROTECTION = "AmazonEC2ContainerServiceV20141113.UpdateTaskProtection"

    __str__ = str.__str__


XAmzTargetUpdateTaskProtectionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateTaskProtection | str, open_enum_validator(XAmzTargetUpdateTaskProtection)
]
