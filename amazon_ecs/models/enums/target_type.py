from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetType(str, Enum):
    """The type of action the lifecycle hook performs. Valid values are: AWS_LAMBDA - Invokes a Lambda function at the
    specified lifecycle stage. This is the default value. PAUSE - Pauses the deployment at the specified lifecycle stage
    until you call ContinueServiceDeployment to continue or roll back. This field is optional. If not specified, the
    default value is AWS_LAMBDA."""

    AWS_LAMBDA = "AWS_LAMBDA"
    PAUSE = "PAUSE"

    __str__ = str.__str__


TargetTypeOrStr: TypeAlias = Annotated[TargetType | str, open_enum_validator(TargetType)]
