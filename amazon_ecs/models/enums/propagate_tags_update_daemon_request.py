from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PropagateTagsUpdateDaemonRequest(str, Enum):
    """Specifies whether to propagate the tags from the daemon to the daemon tasks. If you don't specify a value, the
    tags aren't propagated. You can only propagate tags to daemon tasks during task creation."""

    DAEMON = "DAEMON"
    NONE = "NONE"

    __str__ = str.__str__


PropagateTagsUpdateDaemonRequestOrStr: TypeAlias = Annotated[
    PropagateTagsUpdateDaemonRequest | str, open_enum_validator(PropagateTagsUpdateDaemonRequest)
]
