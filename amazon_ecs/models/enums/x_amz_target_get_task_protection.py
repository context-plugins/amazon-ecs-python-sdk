from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetTaskProtection(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_GET_TASK_PROTECTION = "AmazonEC2ContainerServiceV20141113.GetTaskProtection"

    __str__ = str.__str__


XAmzTargetGetTaskProtectionOrStr: TypeAlias = Annotated[
    XAmzTargetGetTaskProtection | str, open_enum_validator(XAmzTargetGetTaskProtection)
]
