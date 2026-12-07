from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApi(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_CREATE_SERVICE = "AmazonEC2ContainerServiceV20141113.CreateService"

    __str__ = str.__str__


XAmzTargetAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApi | str,
    open_enum_validator(XAmzTargetAmazonEc2ContainerServiceAmazonEcsAmazonElasticContainerServiceEcsApiApi),
]
