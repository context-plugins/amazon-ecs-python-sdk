from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEc2ContainerServiceServiceDeploymentApi(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_SERVICE_DEPLOYMENTS = "AmazonEC2ContainerServiceV20141113.DescribeServiceDeployments"

    __str__ = str.__str__


XAmzTargetAmazonEc2ContainerServiceServiceDeploymentApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEc2ContainerServiceServiceDeploymentApi | str,
    open_enum_validator(XAmzTargetAmazonEc2ContainerServiceServiceDeploymentApi),
]
