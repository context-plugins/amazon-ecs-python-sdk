from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceManagementType(str, Enum):
    """Identifies whether an ECS Service is an Express Service managed by ECS, or managed by the customer. The valid
    values are ECS and CUSTOMER"""

    CUSTOMER = "CUSTOMER"
    ECS = "ECS"

    __str__ = str.__str__


ResourceManagementTypeOrStr: TypeAlias = Annotated[
    ResourceManagementType | str, open_enum_validator(ResourceManagementType)
]
