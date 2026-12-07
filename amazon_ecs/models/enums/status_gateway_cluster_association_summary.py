from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGatewayClusterAssociationSummary(str, Enum):
    """The status of the association."""

    ACTIVE = "ACTIVE"
    DISASSOCIATING = "DISASSOCIATING"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusGatewayClusterAssociationSummaryOrStr: TypeAlias = Annotated[
    StatusGatewayClusterAssociationSummary | str, open_enum_validator(StatusGatewayClusterAssociationSummary)
]
