from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEc2ContainerServiceTaskSetApi(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_CREATE_TASK_SET = "AmazonEC2ContainerServiceV20141113.CreateTaskSet"

    __str__ = str.__str__


XAmzTargetAmazonEc2ContainerServiceTaskSetApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEc2ContainerServiceTaskSetApi | str,
    open_enum_validator(XAmzTargetAmazonEc2ContainerServiceTaskSetApi),
]
