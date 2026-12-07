from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolAmazonEc2ContainerServiceOperationsApi(str, Enum):
    """The protocol used for the network binding."""

    TCP = "tcp"
    UDP = "udp"

    __str__ = str.__str__


ProtocolAmazonEc2ContainerServiceOperationsApiOrStr: TypeAlias = Annotated[
    ProtocolAmazonEc2ContainerServiceOperationsApi | str,
    open_enum_validator(ProtocolAmazonEc2ContainerServiceOperationsApi),
]
