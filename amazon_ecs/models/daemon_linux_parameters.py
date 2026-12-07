from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device import Device, DeviceDict
from .kernel_capabilities import KernelCapabilities, KernelCapabilitiesDict
from .tmpfs import Tmpfs, TmpfsDict


class DaemonLinuxParameters(SdkBaseModel):
    capabilities: Optional[KernelCapabilities] = UNSET
    devices: Optional[list[Device]] = UNSET
    """Any host devices to expose to the container."""

    init_process_enabled: Optional[bool] = Field(default=UNSET, alias="initProcessEnabled")
    """Run an init process inside the container that forwards signals and reaps processes."""

    tmpfs: Optional[list[Tmpfs]] = UNSET
    """The container path, mount options, and size (in MiB) of the tmpfs mount."""


class DaemonLinuxParametersDict(TypedDict):
    capabilities: NotRequired[KernelCapabilitiesDict]
    devices: NotRequired[list[DeviceDict]]
    init_process_enabled: NotRequired[bool]
    tmpfs: NotRequired[list[TmpfsDict]]
