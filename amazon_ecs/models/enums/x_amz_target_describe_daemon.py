from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDaemon(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_DAEMON = "AmazonEC2ContainerServiceV20141113.DescribeDaemon"

    __str__ = str.__str__


XAmzTargetDescribeDaemonOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDaemon | str, open_enum_validator(XAmzTargetDescribeDaemon)
]
