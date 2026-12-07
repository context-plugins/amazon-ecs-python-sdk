from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEc2ContainerServiceGatewayApi(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_ASSOCIATE_GATEWAY_WITH_CLUSTER = "AmazonEC2ContainerServiceV20141113.AssociateGatewayWithCluster"

    __str__ = str.__str__


XAmzTargetAmazonEc2ContainerServiceGatewayApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEc2ContainerServiceGatewayApi | str,
    open_enum_validator(XAmzTargetAmazonEc2ContainerServiceGatewayApi),
]
