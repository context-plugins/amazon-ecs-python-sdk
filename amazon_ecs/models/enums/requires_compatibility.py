from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RequiresCompatibility(str, Enum):
    EC2 = "EC2"
    FARGATE = "FARGATE"
    EXTERNAL = "EXTERNAL"
    MANAGED_INSTANCES = "MANAGED_INSTANCES"

    __str__ = str.__str__


RequiresCompatibilityOrStr: TypeAlias = Annotated[
    RequiresCompatibility | str, open_enum_validator(RequiresCompatibility)
]
