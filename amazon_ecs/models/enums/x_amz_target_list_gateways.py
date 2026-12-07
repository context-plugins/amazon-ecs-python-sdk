from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListGateways(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_GATEWAYS = "AmazonEC2ContainerServiceV20141113.ListGateways"

    __str__ = str.__str__


XAmzTargetListGatewaysOrStr: TypeAlias = Annotated[
    XAmzTargetListGateways | str, open_enum_validator(XAmzTargetListGateways)
]
