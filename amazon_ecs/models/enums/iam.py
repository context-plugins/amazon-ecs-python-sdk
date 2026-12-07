from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Iam(str, Enum):
    """Determines whether to use the Amazon ECS task role defined in a task definition when mounting the Amazon EFS file
    system. If it is turned on, transit encryption must be turned on in the EFSVolumeConfiguration. If this parameter is
    omitted, the default value of DISABLED is used. For more information, see Using Amazon EFS access points in the
    Amazon Elastic Container Service Developer Guide."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


IamOrStr: TypeAlias = Annotated[Iam | str, open_enum_validator(Iam)]
