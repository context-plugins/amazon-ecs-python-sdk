from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListGatewayClusterAssociations(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_GATEWAY_CLUSTER_ASSOCIATIONS = "AmazonEC2ContainerServiceV20141113.ListGatewayClusterAssociations"

    __str__ = str.__str__


XAmzTargetListGatewayClusterAssociationsOrStr: TypeAlias = Annotated[
    XAmzTargetListGatewayClusterAssociations | str, open_enum_validator(XAmzTargetListGatewayClusterAssociations)
]
