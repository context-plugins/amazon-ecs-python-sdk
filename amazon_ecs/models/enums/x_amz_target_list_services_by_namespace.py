from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListServicesByNamespace(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_SERVICES_BY_NAMESPACE = "AmazonEC2ContainerServiceV20141113.ListServicesByNamespace"

    __str__ = str.__str__


XAmzTargetListServicesByNamespaceOrStr: TypeAlias = Annotated[
    XAmzTargetListServicesByNamespace | str, open_enum_validator(XAmzTargetListServicesByNamespace)
]
