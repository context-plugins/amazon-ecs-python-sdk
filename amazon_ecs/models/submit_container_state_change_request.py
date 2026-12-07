from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_binding import NetworkBinding, NetworkBindingDict


class SubmitContainerStateChangeRequest(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The short name or full ARN of the cluster that hosts the container."""

    task: Optional[str] = UNSET
    """The task ID or full Amazon Resource Name (ARN) of the task that hosts the container."""

    container_name: Optional[str] = Field(default=UNSET, alias="containerName")
    """The name of the container."""

    runtime_id: Optional[str] = Field(default=UNSET, alias="runtimeId")
    """The ID of the Docker container."""

    status: Optional[str] = UNSET
    """The status of the state change request."""

    exit_code: Optional[int] = Field(default=UNSET, alias="exitCode")
    """The exit code that's returned for the state change request."""

    reason: Optional[str] = UNSET
    """The reason for the state change request."""

    network_bindings: Optional[list[NetworkBinding]] = Field(default=UNSET, alias="networkBindings")
    """The network bindings of the container."""


class SubmitContainerStateChangeRequestDict(TypedDict):
    cluster: NotRequired[str]
    task: NotRequired[str]
    container_name: NotRequired[str]
    runtime_id: NotRequired[str]
    status: NotRequired[str]
    exit_code: NotRequired[int]
    reason: NotRequired[str]
    network_bindings: NotRequired[list[NetworkBindingDict]]
