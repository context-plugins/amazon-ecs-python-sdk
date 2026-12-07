from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteService(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_SERVICE = "AmazonEC2ContainerServiceV20141113.DeleteService"

    __str__ = str.__str__


XAmzTargetDeleteServiceOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteService | str, open_enum_validator(XAmzTargetDeleteService)
]
