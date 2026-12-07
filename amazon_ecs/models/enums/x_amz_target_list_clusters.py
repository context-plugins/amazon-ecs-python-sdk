from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListClusters(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_CLUSTERS = "AmazonEC2ContainerServiceV20141113.ListClusters"

    __str__ = str.__str__


XAmzTargetListClustersOrStr: TypeAlias = Annotated[
    XAmzTargetListClusters | str, open_enum_validator(XAmzTargetListClusters)
]
