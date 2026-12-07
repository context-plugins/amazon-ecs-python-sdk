from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateService(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_SERVICE = "AmazonEC2ContainerServiceV20141113.UpdateService"

    __str__ = str.__str__


XAmzTargetUpdateServiceOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateService | str, open_enum_validator(XAmzTargetUpdateService)
]
