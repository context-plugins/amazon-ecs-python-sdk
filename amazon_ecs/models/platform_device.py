from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_platform_device import TypePlatformDeviceOrStr


class PlatformDevice(SdkBaseModel):
    id: str
    """The ID for the GPU or Neuron device on the container instance. For GPUs, the available GPU IDs can also be
    obtained on the container instance in the /var/lib/ecs/gpu/nvidia_gpu_info.json file. For Neuron devices, the ID
    corresponds to the device index (for example, 0 for /dev/neuron0)."""

    type_: TypePlatformDeviceOrStr = Field(alias="type")
    """The type of device that's available on the container instance. The supported values are GPU and NEURON_DEVICE."""


class PlatformDeviceDict(TypedDict):
    id: str
    type_: TypePlatformDeviceOrStr
