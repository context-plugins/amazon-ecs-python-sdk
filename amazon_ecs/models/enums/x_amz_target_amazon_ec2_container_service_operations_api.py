from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEc2ContainerServiceOperationsApi(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_CONTINUE_SERVICE_DEPLOYMENT = "AmazonEC2ContainerServiceV20141113.ContinueServiceDeployment"

    __str__ = str.__str__


XAmzTargetAmazonEc2ContainerServiceOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEc2ContainerServiceOperationsApi | str,
    open_enum_validator(XAmzTargetAmazonEc2ContainerServiceOperationsApi),
]
