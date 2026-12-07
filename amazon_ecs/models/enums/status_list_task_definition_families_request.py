from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListTaskDefinitionFamiliesRequest(str, Enum):
    """The task definition family status to filter the ListTaskDefinitionFamilies results with. By default, both ACTIVE
    and INACTIVE task definition families are listed. If this parameter is set to ACTIVE, only task definition families
    that have an ACTIVE task definition revision are returned. If this parameter is set to INACTIVE, only task
    definition families that do not have any ACTIVE task definition revisions are returned. If you paginate the
    resulting output, be sure to keep the status value constant in each subsequent request."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    ALL = "ALL"

    __str__ = str.__str__


StatusListTaskDefinitionFamiliesRequestOrStr: TypeAlias = Annotated[
    StatusListTaskDefinitionFamiliesRequest | str, open_enum_validator(StatusListTaskDefinitionFamiliesRequest)
]
