from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.name_amazon_ec2_container_service_tasks_api import NameAmazonEc2ContainerServiceTasksApiOrStr


class ManagedAgent(SdkBaseModel):
    last_started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastStartedAt")
    """The Unix timestamp for the time when the managed agent was last started."""

    name: Optional[NameAmazonEc2ContainerServiceTasksApiOrStr] = UNSET
    """The name of the managed agent. When the execute command feature is turned on, the managed agent name is
    ExecuteCommandAgent."""

    reason: Optional[str] = UNSET
    """The reason for why the managed agent is in the state it is in."""

    last_status: Optional[str] = Field(default=UNSET, alias="lastStatus")
    """The last known status of the managed agent."""


class ManagedAgentDict(TypedDict):
    last_started_at: NotRequired[RFC3339DateTime]
    name: NotRequired[NameAmazonEc2ContainerServiceTasksApiOrStr]
    reason: NotRequired[str]
    last_status: NotRequired[str]
