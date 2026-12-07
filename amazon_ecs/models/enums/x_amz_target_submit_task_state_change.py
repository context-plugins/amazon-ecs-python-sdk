from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSubmitTaskStateChange(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_SUBMIT_TASK_STATE_CHANGE = "AmazonEC2ContainerServiceV20141113.SubmitTaskStateChange"

    __str__ = str.__str__


XAmzTargetSubmitTaskStateChangeOrStr: TypeAlias = Annotated[
    XAmzTargetSubmitTaskStateChange | str, open_enum_validator(XAmzTargetSubmitTaskStateChange)
]
