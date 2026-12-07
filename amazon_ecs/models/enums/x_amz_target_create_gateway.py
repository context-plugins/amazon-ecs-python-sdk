from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateGateway(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_CREATE_GATEWAY = "AmazonEC2ContainerServiceV20141113.CreateGateway"

    __str__ = str.__str__


XAmzTargetCreateGatewayOrStr: TypeAlias = Annotated[
    XAmzTargetCreateGateway | str, open_enum_validator(XAmzTargetCreateGateway)
]
