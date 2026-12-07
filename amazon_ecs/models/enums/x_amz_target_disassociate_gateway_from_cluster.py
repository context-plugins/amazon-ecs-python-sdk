from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisassociateGatewayFromCluster(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DISASSOCIATE_GATEWAY_FROM_CLUSTER = "AmazonEC2ContainerServiceV20141113.DisassociateGatewayFromCluster"

    __str__ = str.__str__


XAmzTargetDisassociateGatewayFromClusterOrStr: TypeAlias = Annotated[
    XAmzTargetDisassociateGatewayFromCluster | str, open_enum_validator(XAmzTargetDisassociateGatewayFromCluster)
]
