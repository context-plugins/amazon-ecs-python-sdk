from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpDesync(str, Enum):
    """The desync mitigation mode for the load balancers that the gateway manages, which determines how the load
    balancers handle requests that might pose a security risk. The default is defensive."""

    MONITOR = "monitor"
    DEFENSIVE = "defensive"
    STRICTEST = "strictest"

    __str__ = str.__str__


HttpDesyncOrStr: TypeAlias = Annotated[HttpDesync | str, open_enum_validator(HttpDesync)]
