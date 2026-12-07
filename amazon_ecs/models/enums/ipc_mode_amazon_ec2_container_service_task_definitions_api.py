from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpcModeAmazonEc2ContainerServiceTaskDefinitionsApi(str, Enum):
    """The IPC resource namespace to use for the containers in the task. The valid values are host, task, or none. If
    host is specified, then all containers within the tasks that specified the host IPC mode on the same container
    instance share the same IPC resources with the host Amazon EC2 instance. If task is specified, all containers within
    the specified task share the same IPC resources. If none is specified, then IPC resources within the containers of a
    task are private and not shared with other containers in a task or on the container instance. If no value is
    specified, then the IPC resource na"""

    HOST = "host"
    TASK = "task"
    NONE = "none"

    __str__ = str.__str__


IpcModeAmazonEc2ContainerServiceTaskDefinitionsApiOrStr: TypeAlias = Annotated[
    IpcModeAmazonEc2ContainerServiceTaskDefinitionsApi | str,
    open_enum_validator(IpcModeAmazonEc2ContainerServiceTaskDefinitionsApi),
]
