from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateCluster(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_CLUSTER = "AmazonEC2ContainerServiceV20141113.UpdateCluster"

    __str__ = str.__str__


XAmzTargetUpdateClusterOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateCluster | str, open_enum_validator(XAmzTargetUpdateCluster)
]
