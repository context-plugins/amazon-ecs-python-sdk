from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutClusterCapacityProviders(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_PUT_CLUSTER_CAPACITY_PROVIDERS = "AmazonEC2ContainerServiceV20141113.PutClusterCapacityProviders"

    __str__ = str.__str__


XAmzTargetPutClusterCapacityProvidersOrStr: TypeAlias = Annotated[
    XAmzTargetPutClusterCapacityProviders | str, open_enum_validator(XAmzTargetPutClusterCapacityProviders)
]
