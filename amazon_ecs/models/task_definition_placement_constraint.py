from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_task_definition_placement_constraint import TypeTaskDefinitionPlacementConstraintOrStr


class TaskDefinitionPlacementConstraint(SdkBaseModel):
    type_: Optional[TypeTaskDefinitionPlacementConstraintOrStr] = Field(default=UNSET, alias="type")
    """The type of constraint. The MemberOf constraint restricts selection to be from a group of valid candidates."""

    expression: Optional[str] = UNSET
    """A cluster query language expression to apply to the constraint. For more information, see Cluster query language
    in the Amazon Elastic Container Service Developer Guide."""


class TaskDefinitionPlacementConstraintDict(TypedDict):
    type_: NotRequired[TypeTaskDefinitionPlacementConstraintOrStr]
    expression: NotRequired[str]
