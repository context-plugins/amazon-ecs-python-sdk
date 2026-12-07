from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypePlacementConstraint(str, Enum):
    """The type of constraint. Use distinctInstance to ensure that each task in a particular group is running on a
    different container instance. Use memberOf to restrict the selection to a group of valid candidates."""

    DISTINCT_INSTANCE = "distinctInstance"
    MEMBER_OF = "memberOf"

    __str__ = str.__str__


TypePlacementConstraintOrStr: TypeAlias = Annotated[
    TypePlacementConstraint | str, open_enum_validator(TypePlacementConstraint)
]
