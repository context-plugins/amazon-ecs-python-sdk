from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDaemonTaskDefinitions(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_LIST_DAEMON_TASK_DEFINITIONS = "AmazonEC2ContainerServiceV20141113.ListDaemonTaskDefinitions"

    __str__ = str.__str__


XAmzTargetListDaemonTaskDefinitionsOrStr: TypeAlias = Annotated[
    XAmzTargetListDaemonTaskDefinitions | str, open_enum_validator(XAmzTargetListDaemonTaskDefinitions)
]
