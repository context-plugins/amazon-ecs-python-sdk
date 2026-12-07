from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListServices(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_SERVICES = "AmazonEC2ContainerServiceV20141113.ListServices"

    __str__ = str.__str__


XAmzTargetListServicesOrStr: TypeAlias = Annotated[
    XAmzTargetListServices | str, open_enum_validator(XAmzTargetListServices)
]
