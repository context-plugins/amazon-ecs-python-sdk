from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateContainerAgent(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_UPDATE_CONTAINER_AGENT = "AmazonEC2ContainerServiceV20141113.UpdateContainerAgent"

    __str__ = str.__str__


XAmzTargetUpdateContainerAgentOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateContainerAgent | str, open_enum_validator(XAmzTargetUpdateContainerAgent)
]
