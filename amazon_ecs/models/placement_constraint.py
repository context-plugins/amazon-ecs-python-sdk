from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_placement_constraint import TypePlacementConstraintOrStr


class PlacementConstraint(SdkBaseModel):
    type_: Optional[TypePlacementConstraintOrStr] = Field(default=UNSET, alias="type")
    """The type of constraint. Use distinctInstance to ensure that each task in a particular group is running on a
    different container instance. Use memberOf to restrict the selection to a group of valid candidates."""

    expression: Optional[str] = UNSET
    """A cluster query language expression to apply to the constraint. The expression can have a maximum length of 2000
    characters. You can't specify an expression if the constraint type is distinctInstance. For more information, see
    Cluster query language in the Amazon Elastic Container Service Developer Guide."""


class PlacementConstraintDict(TypedDict):
    type_: NotRequired[TypePlacementConstraintOrStr]
    expression: NotRequired[str]
