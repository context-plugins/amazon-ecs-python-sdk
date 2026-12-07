from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEc2ContainerServiceCapacityProvidersApi(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_CAPACITY_PROVIDERS = "AmazonEC2ContainerServiceV20141113.DescribeCapacityProviders"

    __str__ = str.__str__


XAmzTargetAmazonEc2ContainerServiceCapacityProvidersApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEc2ContainerServiceCapacityProvidersApi | str,
    open_enum_validator(XAmzTargetAmazonEc2ContainerServiceCapacityProvidersApi),
]
