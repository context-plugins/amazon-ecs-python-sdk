from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopServiceDeployment(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_STOP_SERVICE_DEPLOYMENT = "AmazonEC2ContainerServiceV20141113.StopServiceDeployment"

    __str__ = str.__str__


XAmzTargetStopServiceDeploymentOrStr: TypeAlias = Annotated[
    XAmzTargetStopServiceDeployment | str, open_enum_validator(XAmzTargetStopServiceDeployment)
]
