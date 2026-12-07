from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PropagateTagsAmazonEc2ContainerServiceDaemonApi(str, Enum):
    """Specifies whether to propagate the tags from the daemon to the daemon tasks. If you don't specify a value, the
    tags aren't propagated. You can only propagate tags to daemon tasks during task creation. To add tags to a task
    after task creation, use the TagResource API action."""

    DAEMON = "DAEMON"
    NONE = "NONE"

    __str__ = str.__str__


PropagateTagsAmazonEc2ContainerServiceDaemonApiOrStr: TypeAlias = Annotated[
    PropagateTagsAmazonEc2ContainerServiceDaemonApi | str,
    open_enum_validator(PropagateTagsAmazonEc2ContainerServiceDaemonApi),
]
