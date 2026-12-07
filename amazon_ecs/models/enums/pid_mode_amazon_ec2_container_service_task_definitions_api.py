from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PidModeAmazonEc2ContainerServiceTaskDefinitionsApi(str, Enum):
    """The process namespace to use for the containers in the task. The valid values are host or task. On Fargate for
    Linux containers, the only valid value is task. For example, monitoring sidecars might need pidMode to access
    information about other containers running in the same task. If host is specified, all containers within the tasks
    that specified the host PID mode on the same container instance share the same process namespace with the host
    Amazon EC2 instance. If task is specified, all containers within the specified task share the same process
    namespace. If no value is specified, the The d"""

    HOST = "host"
    TASK = "task"

    __str__ = str.__str__


PidModeAmazonEc2ContainerServiceTaskDefinitionsApiOrStr: TypeAlias = Annotated[
    PidModeAmazonEc2ContainerServiceTaskDefinitionsApi | str,
    open_enum_validator(PidModeAmazonEc2ContainerServiceTaskDefinitionsApi),
]
