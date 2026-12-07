from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEc2ContainerServiceExpressGatewayServiceApi(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_CREATE_EXPRESS_GATEWAY_SERVICE = "AmazonEC2ContainerServiceV20141113.CreateExpressGatewayService"

    __str__ = str.__str__


XAmzTargetAmazonEc2ContainerServiceExpressGatewayServiceApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEc2ContainerServiceExpressGatewayServiceApi | str,
    open_enum_validator(XAmzTargetAmazonEc2ContainerServiceExpressGatewayServiceApi),
]
