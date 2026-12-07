from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceManagementTypeListServicesRequest(str, Enum):
    """The resourceManagementType type to use when filtering the ListServices results."""

    CUSTOMER = "CUSTOMER"
    ECS = "ECS"

    __str__ = str.__str__


ResourceManagementTypeListServicesRequestOrStr: TypeAlias = Annotated[
    ResourceManagementTypeListServicesRequest | str, open_enum_validator(ResourceManagementTypeListServicesRequest)
]
