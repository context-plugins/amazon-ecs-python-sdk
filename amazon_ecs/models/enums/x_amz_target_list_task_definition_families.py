from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTaskDefinitionFamilies(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_TASK_DEFINITION_FAMILIES = "AmazonEC2ContainerServiceV20141113.ListTaskDefinitionFamilies"

    __str__ = str.__str__


XAmzTargetListTaskDefinitionFamiliesOrStr: TypeAlias = Annotated[
    XAmzTargetListTaskDefinitionFamilies | str, open_enum_validator(XAmzTargetListTaskDefinitionFamilies)
]
