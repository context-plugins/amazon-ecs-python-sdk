from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccessTypeGatewayConnectorFilters(str, Enum):
    PUBLIC = "PUBLIC"
    PRIVATE = "PRIVATE"

    __str__ = str.__str__


AccessTypeGatewayConnectorFiltersOrStr: TypeAlias = Annotated[
    AccessTypeGatewayConnectorFilters | str, open_enum_validator(AccessTypeGatewayConnectorFilters)
]
