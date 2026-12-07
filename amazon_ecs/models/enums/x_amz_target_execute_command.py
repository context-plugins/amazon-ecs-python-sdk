from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetExecuteCommand(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_EXECUTE_COMMAND = "AmazonEC2ContainerServiceV20141113.ExecuteCommand"

    __str__ = str.__str__


XAmzTargetExecuteCommandOrStr: TypeAlias = Annotated[
    XAmzTargetExecuteCommand | str, open_enum_validator(XAmzTargetExecuteCommand)
]
