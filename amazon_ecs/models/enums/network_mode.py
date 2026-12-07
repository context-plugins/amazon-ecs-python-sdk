from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NetworkMode(str, Enum):
    """The Docker networking mode to use for the containers in the task. The valid values are none, bridge, awsvpc, and
    host. If no network mode is specified, the default is bridge. For Amazon ECS tasks on Fargate, the awsvpc network
    mode is required. For Amazon ECS tasks on Amazon EC2 Linux instances, any network mode can be used. For Amazon ECS
    tasks on Amazon EC2 Windows instances, &lt;default&gt; or awsvpc can be used. If the network mode is set to none,
    you cannot specify port mappings in your container definitions, and the tasks containers do not have external
    connectivity. The host and awsvpc"""

    BRIDGE = "bridge"
    HOST = "host"
    AWSVPC = "awsvpc"
    NONE = "none"

    __str__ = str.__str__


NetworkModeOrStr: TypeAlias = Annotated[NetworkMode | str, open_enum_validator(NetworkMode)]
