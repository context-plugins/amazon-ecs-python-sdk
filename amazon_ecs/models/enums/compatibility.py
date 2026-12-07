from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Compatibility(str, Enum):
    EC2 = "EC2"
    FARGATE = "FARGATE"
    EXTERNAL = "EXTERNAL"
    MANAGED_INSTANCES = "MANAGED_INSTANCES"

    __str__ = str.__str__


CompatibilityOrStr: TypeAlias = Annotated[Compatibility | str, open_enum_validator(Compatibility)]
