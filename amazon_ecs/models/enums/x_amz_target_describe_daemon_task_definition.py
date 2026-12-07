from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDaemonTaskDefinition(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_DESCRIBE_DAEMON_TASK_DEFINITION = "AmazonEC2ContainerServiceV20141113.DescribeDaemonTaskDefinition"

    __str__ = str.__str__


XAmzTargetDescribeDaemonTaskDefinitionOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDaemonTaskDefinition | str, open_enum_validator(XAmzTargetDescribeDaemonTaskDefinition)
]
