from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SharingMode(str, Enum):
    """How the GPU is shared between containers. Valid values: IDLE - No containers are assigned to the GPU, and all of
    its memory is available. NVIDIA_MPS - One or more containers share the GPU by using NVIDIA Multi-Process Service
    (MPS). DEDICATED - One container has exclusive use of the GPU."""

    IDLE = "IDLE"
    NVIDIA_MPS = "NVIDIA_MPS"
    DEDICATED = "DEDICATED"

    __str__ = str.__str__


SharingModeOrStr: TypeAlias = Annotated[SharingMode | str, open_enum_validator(SharingMode)]
