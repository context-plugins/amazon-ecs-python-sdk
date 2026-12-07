from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpAddressType(str, Enum):
    """The IP address type for the load balancers that the gateway manages. The default is dualstack."""

    IPV4 = "ipv4"
    DUALSTACK = "dualstack"
    DUALSTACK_WITHOUT_PUBLIC_IPV4 = "dualstack-without-public-ipv4"

    __str__ = str.__str__


IpAddressTypeOrStr: TypeAlias = Annotated[IpAddressType | str, open_enum_validator(IpAddressType)]
