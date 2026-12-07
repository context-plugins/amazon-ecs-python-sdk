from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AssignPublicIp(str, Enum):
    """Whether the task's elastic network interface receives a public IP address. Consider the following when you set
    this value: When you use create-service or update-service, the default is DISABLED. When the service
    deploymentController is ECS, the value must be DISABLED."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


AssignPublicIpOrStr: TypeAlias = Annotated[AssignPublicIp | str, open_enum_validator(AssignPublicIp)]
