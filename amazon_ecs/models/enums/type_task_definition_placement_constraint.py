from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeTaskDefinitionPlacementConstraint(str, Enum):
    """The type of constraint. The MemberOf constraint restricts selection to be from a group of valid candidates."""

    MEMBER_OF = "memberOf"

    __str__ = str.__str__


TypeTaskDefinitionPlacementConstraintOrStr: TypeAlias = Annotated[
    TypeTaskDefinitionPlacementConstraint | str, open_enum_validator(TypeTaskDefinitionPlacementConstraint)
]
