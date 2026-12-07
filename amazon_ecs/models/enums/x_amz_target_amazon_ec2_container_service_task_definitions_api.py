from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEc2ContainerServiceTaskDefinitionsApi(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DEREGISTER_TASK_DEFINITION = "AmazonEC2ContainerServiceV20141113.DeregisterTaskDefinition"

    __str__ = str.__str__


XAmzTargetAmazonEc2ContainerServiceTaskDefinitionsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEc2ContainerServiceTaskDefinitionsApi | str,
    open_enum_validator(XAmzTargetAmazonEc2ContainerServiceTaskDefinitionsApi),
]
