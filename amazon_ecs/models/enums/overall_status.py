from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OverallStatus(str, Enum):
    """The overall health status of the container instance. This is an aggregate status of all container instance health
    checks."""

    OK = "OK"
    IMPAIRED = "IMPAIRED"
    INSUFFICIENT_DATA = "INSUFFICIENT_DATA"
    INITIALIZING = "INITIALIZING"

    __str__ = str.__str__


OverallStatusOrStr: TypeAlias = Annotated[OverallStatus | str, open_enum_validator(OverallStatus)]
