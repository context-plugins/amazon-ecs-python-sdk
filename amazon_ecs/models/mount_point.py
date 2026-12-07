from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MountPoint(SdkBaseModel):
    source_volume: Optional[str] = Field(default=UNSET, alias="sourceVolume")
    """The name of the volume to mount. Must be a volume name referenced in the name parameter of task definition
    volume."""

    container_path: Optional[str] = Field(default=UNSET, alias="containerPath")
    """The path on the container to mount the host volume at."""

    read_only: Optional[bool] = Field(default=UNSET, alias="readOnly")
    """If this value is true, the container has read-only access to the volume. If this value is false, then the
    container can write to the volume. The default value is false."""


class MountPointDict(TypedDict):
    source_volume: NotRequired[str]
    container_path: NotRequired[str]
    read_only: NotRequired[bool]
