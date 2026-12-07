from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Connectivity(str, Enum):
    """The connectivity status of a task."""

    CONNECTED = "CONNECTED"
    DISCONNECTED = "DISCONNECTED"

    __str__ = str.__str__


ConnectivityOrStr: TypeAlias = Annotated[Connectivity | str, open_enum_validator(Connectivity)]
