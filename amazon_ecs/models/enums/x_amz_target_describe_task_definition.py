from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeTaskDefinition(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_TASK_DEFINITION = "AmazonEC2ContainerServiceV20141113.DescribeTaskDefinition"

    __str__ = str.__str__


XAmzTargetDescribeTaskDefinitionOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeTaskDefinition | str, open_enum_validator(XAmzTargetDescribeTaskDefinition)
]
