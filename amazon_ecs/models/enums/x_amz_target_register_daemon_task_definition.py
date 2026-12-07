from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRegisterDaemonTaskDefinition(str, Enum):
    AMAZON_EC2_CONTAINER_SERVICE_V20141113_REGISTER_DAEMON_TASK_DEFINITION = "AmazonEC2ContainerServiceV20141113.RegisterDaemonTaskDefinition"

    __str__ = str.__str__


XAmzTargetRegisterDaemonTaskDefinitionOrStr: TypeAlias = Annotated[
    XAmzTargetRegisterDaemonTaskDefinition | str, open_enum_validator(XAmzTargetRegisterDaemonTaskDefinition)
]
