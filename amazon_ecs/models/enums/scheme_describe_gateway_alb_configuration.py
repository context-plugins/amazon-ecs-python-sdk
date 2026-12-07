from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SchemeDescribeGatewayAlbConfiguration(str, Enum):
    """Specifies whether the load balancers the gateway manages are internet-facing or internal."""

    INTERNET_FACING = "internet-facing"
    INTERNAL = "internal"

    __str__ = str.__str__


SchemeDescribeGatewayAlbConfigurationOrStr: TypeAlias = Annotated[
    SchemeDescribeGatewayAlbConfiguration | str, open_enum_validator(SchemeDescribeGatewayAlbConfiguration)
]
