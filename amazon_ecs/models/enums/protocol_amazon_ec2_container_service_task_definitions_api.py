from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolAmazonEc2ContainerServiceTaskDefinitionsApi(str, Enum):
    """The protocol that's used for the port mapping. Valid values are tcp and udp (case-sensitive). The default is tcp.
    Amazon ECS treats any other specified value as tcp. protocol is immutable in a Service Connect service. To update
    this field, you must delete and redeploy the service."""

    TCP = "tcp"
    UDP = "udp"

    __str__ = str.__str__


ProtocolAmazonEc2ContainerServiceTaskDefinitionsApiOrStr: TypeAlias = Annotated[
    ProtocolAmazonEc2ContainerServiceTaskDefinitionsApi | str,
    open_enum_validator(ProtocolAmazonEc2ContainerServiceTaskDefinitionsApi),
]
