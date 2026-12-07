from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEc2ContainerServiceDaemonApi(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_CREATE_DAEMON = "AmazonEC2ContainerServiceV20141113.CreateDaemon"

    __str__ = str.__str__


XAmzTargetAmazonEc2ContainerServiceDaemonApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEc2ContainerServiceDaemonApi | str,
    open_enum_validator(XAmzTargetAmazonEc2ContainerServiceDaemonApi),
]
