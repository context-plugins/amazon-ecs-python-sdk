from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VolumeFrom(SdkBaseModel):
    source_container: Optional[str] = Field(default=UNSET, alias="sourceContainer")
    """The name of another container within the same task definition to mount volumes from."""

    read_only: Optional[bool] = Field(default=UNSET, alias="readOnly")
    """If this value is true, the container has read-only access to the volume. If this value is false, then the
    container can write to the volume. The default value is false."""


class VolumeFromDict(TypedDict):
    source_container: NotRequired[str]
    read_only: NotRequired[bool]
