from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEc2ContainerServiceTasksApi(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_TASKS = "AmazonEC2ContainerServiceV20141113.ListTasks"

    __str__ = str.__str__


XAmzTargetAmazonEc2ContainerServiceTasksApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEc2ContainerServiceTasksApi | str, open_enum_validator(XAmzTargetAmazonEc2ContainerServiceTasksApi)
]
