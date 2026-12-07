from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteExpressGatewayService(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_EXPRESS_GATEWAY_SERVICE = "AmazonEC2ContainerServiceV20141113.DeleteExpressGatewayService"

    __str__ = str.__str__


XAmzTargetDeleteExpressGatewayServiceOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteExpressGatewayService | str, open_enum_validator(XAmzTargetDeleteExpressGatewayService)
]
