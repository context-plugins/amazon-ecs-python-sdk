from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .f_sx_windows_file_server_authorization_config import (
    FSxWindowsFileServerAuthorizationConfig,
    FSxWindowsFileServerAuthorizationConfigDict,
)


class FSxWindowsFileServerVolumeConfiguration(SdkBaseModel):
    file_system_id: str = Field(alias="fileSystemId")
    """The Amazon FSx for Windows File Server file system ID to use."""

    root_directory: str = Field(alias="rootDirectory")
    """The directory within the Amazon FSx for Windows File Server file system to mount as the root directory inside the
    host."""

    authorization_config: FSxWindowsFileServerAuthorizationConfig = Field(alias="authorizationConfig")


class FSxWindowsFileServerVolumeConfigurationDict(TypedDict):
    file_system_id: str
    root_directory: str
    authorization_config: FSxWindowsFileServerAuthorizationConfigDict
