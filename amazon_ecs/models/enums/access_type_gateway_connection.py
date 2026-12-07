from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccessTypeGatewayConnection(str, Enum):
    """The access type of the gateway ingress path. Valid values: PUBLIC - The ingress path is publicly accessible.
    PRIVATE - The ingress path is only accessible privately."""

    PUBLIC = "PUBLIC"
    PRIVATE = "PRIVATE"

    __str__ = str.__str__


AccessTypeGatewayConnectionOrStr: TypeAlias = Annotated[
    AccessTypeGatewayConnection | str, open_enum_validator(AccessTypeGatewayConnection)
]
