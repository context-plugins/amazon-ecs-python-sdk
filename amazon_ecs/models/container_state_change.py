from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_binding import NetworkBinding, NetworkBindingDict


class ContainerStateChange(SdkBaseModel):
    container_name: Optional[str] = Field(default=UNSET, alias="containerName")
    """The name of the container."""

    image_digest: Optional[str] = Field(default=UNSET, alias="imageDigest")
    """The container image SHA 256 digest."""

    runtime_id: Optional[str] = Field(default=UNSET, alias="runtimeId")
    """The ID of the Docker container."""

    exit_code: Optional[int] = Field(default=UNSET, alias="exitCode")
    """The exit code for the container, if the state change is a result of the container exiting."""

    network_bindings: Optional[list[NetworkBinding]] = Field(default=UNSET, alias="networkBindings")
    """Any network bindings that are associated with the container."""

    reason: Optional[str] = UNSET
    """The reason for the state change."""

    status: Optional[str] = UNSET
    """The status of the container."""


class ContainerStateChangeDict(TypedDict):
    container_name: NotRequired[str]
    image_digest: NotRequired[str]
    runtime_id: NotRequired[str]
    exit_code: NotRequired[int]
    network_bindings: NotRequired[list[NetworkBindingDict]]
    reason: NotRequired[str]
    status: NotRequired[str]
