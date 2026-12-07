from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEc2ContainerServiceDaemonTaskDefinitionApi(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DELETE_DAEMON_TASK_DEFINITION = "AmazonEC2ContainerServiceV20141113.DeleteDaemonTaskDefinition"

    __str__ = str.__str__


XAmzTargetAmazonEc2ContainerServiceDaemonTaskDefinitionApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEc2ContainerServiceDaemonTaskDefinitionApi | str,
    open_enum_validator(XAmzTargetAmazonEc2ContainerServiceDaemonTaskDefinitionApi),
]
