from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypePlatformDevice(str, Enum):
    """The type of device that's available on the container instance. The supported values are GPU and NEURON_DEVICE."""

    GPU = "GPU"
    NEURON_DEVICE = "NEURON_DEVICE"

    __str__ = str.__str__


TypePlatformDeviceOrStr: TypeAlias = Annotated[TypePlatformDevice | str, open_enum_validator(TypePlatformDevice)]
