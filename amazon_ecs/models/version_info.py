from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VersionInfo(SdkBaseModel):
    agent_version: Optional[str] = Field(default=UNSET, alias="agentVersion")
    """The version number of the Amazon ECS container agent."""

    agent_hash: Optional[str] = Field(default=UNSET, alias="agentHash")
    """The Git commit hash for the Amazon ECS container agent build on the amazon-ecs-agent GitHub repository."""

    docker_version: Optional[str] = Field(default=UNSET, alias="dockerVersion")
    """The Docker version that's running on the container instance."""


class VersionInfoDict(TypedDict):
    agent_version: NotRequired[str]
    agent_hash: NotRequired[str]
    docker_version: NotRequired[str]
