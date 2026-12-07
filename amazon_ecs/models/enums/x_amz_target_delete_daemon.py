from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDaemon(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_DAEMON = "AmazonEC2ContainerServiceV20141113.DeleteDaemon"

    __str__ = str.__str__


XAmzTargetDeleteDaemonOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDaemon | str, open_enum_validator(XAmzTargetDeleteDaemon)
]
