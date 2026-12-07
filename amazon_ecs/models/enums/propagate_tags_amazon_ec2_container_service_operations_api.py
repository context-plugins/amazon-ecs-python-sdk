from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PropagateTagsAmazonEc2ContainerServiceOperationsApi(str, Enum):
    """Specifies whether tags are propagated from the daemon to the daemon tasks."""

    DAEMON = "DAEMON"
    NONE = "NONE"

    __str__ = str.__str__


PropagateTagsAmazonEc2ContainerServiceOperationsApiOrStr: TypeAlias = Annotated[
    PropagateTagsAmazonEc2ContainerServiceOperationsApi | str,
    open_enum_validator(PropagateTagsAmazonEc2ContainerServiceOperationsApi),
]
