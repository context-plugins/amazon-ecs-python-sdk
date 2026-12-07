from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.permission import PermissionOrStr


class Device(SdkBaseModel):
    host_path: str = Field(alias="hostPath")
    """The path for the device on the host container instance."""

    container_path: Optional[str] = Field(default=UNSET, alias="containerPath")
    """The path inside the container at which to expose the host device."""

    permissions: Optional[list[PermissionOrStr]] = UNSET
    """The explicit permissions to provide to the container for the device. By default, the container has permissions
    for read, write, and mknod for the device."""


class DeviceDict(TypedDict):
    host_path: str
    container_path: NotRequired[str]
    permissions: NotRequired[list[PermissionOrStr]]
