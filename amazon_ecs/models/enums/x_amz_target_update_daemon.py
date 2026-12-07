from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDaemon(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_DAEMON = "AmazonEC2ContainerServiceV20141113.UpdateDaemon"

    __str__ = str.__str__


XAmzTargetUpdateDaemonOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDaemon | str, open_enum_validator(XAmzTargetUpdateDaemon)
]
