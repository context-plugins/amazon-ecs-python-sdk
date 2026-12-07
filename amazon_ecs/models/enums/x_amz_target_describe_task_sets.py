from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeTaskSets(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_TASK_SETS = "AmazonEC2ContainerServiceV20141113.DescribeTaskSets"

    __str__ = str.__str__


XAmzTargetDescribeTaskSetsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeTaskSets | str, open_enum_validator(XAmzTargetDescribeTaskSets)
]
