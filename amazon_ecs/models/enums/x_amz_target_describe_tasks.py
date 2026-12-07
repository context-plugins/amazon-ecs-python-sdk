from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeTasks(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_TASKS = "AmazonEC2ContainerServiceV20141113.DescribeTasks"

    __str__ = str.__str__


XAmzTargetDescribeTasksOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeTasks | str, open_enum_validator(XAmzTargetDescribeTasks)
]
