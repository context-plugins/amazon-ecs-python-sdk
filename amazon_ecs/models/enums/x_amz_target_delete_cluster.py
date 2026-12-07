from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteCluster(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_CLUSTER = "AmazonEC2ContainerServiceV20141113.DeleteCluster"

    __str__ = str.__str__


XAmzTargetDeleteClusterOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteCluster | str, open_enum_validator(XAmzTargetDeleteCluster)
]
