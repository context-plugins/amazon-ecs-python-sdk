from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DaemonContainerImage(SdkBaseModel):
    container_name: Optional[str] = Field(default=UNSET, alias="containerName")
    """The name of the container."""

    image_digest: Optional[str] = Field(default=UNSET, alias="imageDigest")
    """The container image digest."""

    image: Optional[str] = UNSET
    """The container image."""


class DaemonContainerImageDict(TypedDict):
    container_name: NotRequired[str]
    image_digest: NotRequired[str]
    image: NotRequired[str]
