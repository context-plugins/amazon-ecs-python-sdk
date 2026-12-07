from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .attachment_state_change import AttachmentStateChange, AttachmentStateChangeDict
from .container_state_change import ContainerStateChange, ContainerStateChangeDict
from .managed_agent_state_change import ManagedAgentStateChange, ManagedAgentStateChangeDict


class SubmitTaskStateChangeRequest(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The short name or full Amazon Resource Name (ARN) of the cluster that hosts the task."""

    task: Optional[str] = UNSET
    """The task ID or full ARN of the task in the state change request."""

    status: Optional[str] = UNSET
    """The status of the state change request."""

    reason: Optional[str] = UNSET
    """The reason for the state change request."""

    containers: Optional[list[ContainerStateChange]] = UNSET
    """Any containers that's associated with the state change request."""

    attachments: Optional[list[AttachmentStateChange]] = UNSET
    """Any attachments associated with the state change request."""

    managed_agents: Optional[list[ManagedAgentStateChange]] = Field(default=UNSET, alias="managedAgents")
    """The details for the managed agent that's associated with the task."""

    pull_started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="pullStartedAt")
    """The Unix timestamp for the time when the container image pull started."""

    pull_stopped_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="pullStoppedAt")
    """The Unix timestamp for the time when the container image pull completed."""

    execution_stopped_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="executionStoppedAt")
    """The Unix timestamp for the time when the task execution stopped."""


class SubmitTaskStateChangeRequestDict(TypedDict):
    cluster: NotRequired[str]
    task: NotRequired[str]
    status: NotRequired[str]
    reason: NotRequired[str]
    containers: NotRequired[list[ContainerStateChangeDict]]
    attachments: NotRequired[list[AttachmentStateChangeDict]]
    managed_agents: NotRequired[list[ManagedAgentStateChangeDict]]
    pull_started_at: NotRequired[RFC3339DateTime]
    pull_stopped_at: NotRequired[RFC3339DateTime]
    execution_stopped_at: NotRequired[RFC3339DateTime]
