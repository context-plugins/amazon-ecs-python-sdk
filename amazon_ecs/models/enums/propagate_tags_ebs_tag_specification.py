from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PropagateTagsEbsTagSpecification(str, Enum):
    """Determines whether to propagate the tags from the task definition to the Amazon EBS volume. Tags can only
    propagate to a SERVICE specified in ServiceVolumeConfiguration. If no value is specified, the tags aren't
    propagated."""

    TASK_DEFINITION = "TASK_DEFINITION"
    SERVICE = "SERVICE"
    NONE = "NONE"

    __str__ = str.__str__


PropagateTagsEbsTagSpecificationOrStr: TypeAlias = Annotated[
    PropagateTagsEbsTagSpecification | str, open_enum_validator(PropagateTagsEbsTagSpecification)
]
