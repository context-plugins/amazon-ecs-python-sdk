from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRegisterTaskDefinition(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_REGISTER_TASK_DEFINITION = "AmazonEC2ContainerServiceV20141113.RegisterTaskDefinition"

    __str__ = str.__str__


XAmzTargetRegisterTaskDefinitionOrStr: TypeAlias = Annotated[
    XAmzTargetRegisterTaskDefinition | str, open_enum_validator(XAmzTargetRegisterTaskDefinition)
]
