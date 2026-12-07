from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateServicePrimaryTaskSet(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_SERVICE_PRIMARY_TASK_SET = "AmazonEC2ContainerServiceV20141113.UpdateServicePrimaryTaskSet"

    __str__ = str.__str__


XAmzTargetUpdateServicePrimaryTaskSetOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateServicePrimaryTaskSet | str, open_enum_validator(XAmzTargetUpdateServicePrimaryTaskSet)
]
