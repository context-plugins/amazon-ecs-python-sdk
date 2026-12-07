from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentUpdateStatus(str, Enum):
    """The status of the most recent agent update. If an update wasn't ever requested, this value is NULL."""

    PENDING = "PENDING"
    STAGING = "STAGING"
    STAGED = "STAGED"
    UPDATING = "UPDATING"
    UPDATED = "UPDATED"
    FAILED = "FAILED"

    __str__ = str.__str__


AgentUpdateStatusOrStr: TypeAlias = Annotated[AgentUpdateStatus | str, open_enum_validator(AgentUpdateStatus)]
