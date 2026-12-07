from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceServiceRevisionCleanup(str, Enum):
    """The time when Amazon ECS removes the source revisions' tasks relative to deployment completion. The valid values
    are: BLOCKING—Amazon ECS removes the previous tasks before it marks the deployment as successful. DEFERRED—Amazon
    ECS marks the deployment successful, and then removes the previous tasks in the background."""

    BLOCKING = "BLOCKING"
    DEFERRED = "DEFERRED"

    __str__ = str.__str__


SourceServiceRevisionCleanupOrStr: TypeAlias = Annotated[
    SourceServiceRevisionCleanup | str, open_enum_validator(SourceServiceRevisionCleanup)
]
