from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HostVolumeProperties(SdkBaseModel):
    source_path: Optional[str] = Field(default=UNSET, alias="sourcePath")
    """When the host parameter is used, specify a sourcePath to declare the path on the host container instance that's
    presented to the container. If this parameter is empty, then the Docker daemon has assigned a host path for you. If
    the host parameter contains a sourcePath file location, then the data volume persists at the specified location on
    the host container instance until you delete it manually. If the sourcePath value doesn't exist on the host
    container instance, the Docker daemon creates it. If the location does exist, the contents of the source path folder
    are exported. If you're using th"""


class HostVolumePropertiesDict(TypedDict):
    source_path: NotRequired[str]
