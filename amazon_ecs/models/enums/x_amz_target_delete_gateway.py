from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteGateway(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_GATEWAY = "AmazonEC2ContainerServiceV20141113.DeleteGateway"

    __str__ = str.__str__


XAmzTargetDeleteGatewayOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteGateway | str, open_enum_validator(XAmzTargetDeleteGateway)
]
