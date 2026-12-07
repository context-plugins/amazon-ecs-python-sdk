from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Protocol(str, Enum):
    """The protocol for the load balancer listener is HTTPS. No other protocol is supported."""

    HTTP = "HTTP"
    HTTPS = "HTTPS"

    __str__ = str.__str__


ProtocolOrStr: TypeAlias = Annotated[Protocol | str, open_enum_validator(Protocol)]
