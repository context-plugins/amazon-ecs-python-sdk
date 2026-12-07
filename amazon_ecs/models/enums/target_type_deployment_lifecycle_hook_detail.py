from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetTypeDeploymentLifecycleHookDetail(str, Enum):
    """The type of action the lifecycle hook performs, such as AWS_LAMBDA or PAUSE."""

    AWS_LAMBDA = "AWS_LAMBDA"
    PAUSE = "PAUSE"

    __str__ = str.__str__


TargetTypeDeploymentLifecycleHookDetailOrStr: TypeAlias = Annotated[
    TargetTypeDeploymentLifecycleHookDetail | str, open_enum_validator(TargetTypeDeploymentLifecycleHookDetail)
]
