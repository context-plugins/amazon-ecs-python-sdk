from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeClusters(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_CLUSTERS = "AmazonEC2ContainerServiceV20141113.DescribeClusters"

    __str__ = str.__str__


XAmzTargetDescribeClustersOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeClusters | str, open_enum_validator(XAmzTargetDescribeClusters)
]
