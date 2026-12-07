from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateGateway(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_GATEWAY = "AmazonEC2ContainerServiceV20141113.UpdateGateway"

    __str__ = str.__str__


XAmzTargetUpdateGatewayOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateGateway | str, open_enum_validator(XAmzTargetUpdateGateway)
]
