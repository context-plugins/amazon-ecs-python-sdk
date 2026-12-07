from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ManagedAgentStateChange(SdkBaseModel):
    container_name: str = Field(alias="containerName")
    """The name of the container that's associated with the managed agent."""

    managed_agent_name: Literal["ExecuteCommandAgent"] = Field(default="ExecuteCommandAgent", alias="managedAgentName")
    """The name of the managed agent."""

    status: str
    """The status of the managed agent."""

    reason: Optional[str] = UNSET
    """The reason for the status of the managed agent."""


class ManagedAgentStateChangeDict(TypedDict):
    container_name: str
    managed_agent_name: Literal["ExecuteCommandAgent"]
    status: str
    reason: NotRequired[str]
