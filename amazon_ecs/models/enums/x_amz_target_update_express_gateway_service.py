from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateExpressGatewayService(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_EXPRESS_GATEWAY_SERVICE = "AmazonEC2ContainerServiceV20141113.UpdateExpressGatewayService"

    __str__ = str.__str__


XAmzTargetUpdateExpressGatewayServiceOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateExpressGatewayService | str, open_enum_validator(XAmzTargetUpdateExpressGatewayService)
]
