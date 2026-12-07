from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSubmitContainerStateChange(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_SUBMIT_CONTAINER_STATE_CHANGE = "AmazonEC2ContainerServiceV20141113.SubmitContainerStateChange"

    __str__ = str.__str__


XAmzTargetSubmitContainerStateChangeOrStr: TypeAlias = Annotated[
    XAmzTargetSubmitContainerStateChange | str, open_enum_validator(XAmzTargetSubmitContainerStateChange)
]
