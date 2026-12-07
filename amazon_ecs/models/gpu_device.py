from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.sharing_mode import SharingModeOrStr


class GpuDevice(SdkBaseModel):
    gpu_id: Optional[str] = Field(default=UNSET, alias="gpuId")
    """The ID of the GPU. This ID matches the GPU IDs in the gpuIds of the containers that Amazon ECS assigned to the
    GPU."""

    sharing_mode: Optional[SharingModeOrStr] = Field(default=UNSET, alias="sharingMode")
    """How the GPU is shared between containers. Valid values: IDLE - No containers are assigned to the GPU, and all of
    its memory is available. NVIDIA_MPS - One or more containers share the GPU by using NVIDIA Multi-Process Service
    (MPS). DEDICATED - One container has exclusive use of the GPU."""

    total_memory_in_mi_b: Optional[int] = Field(default=UNSET, alias="totalMemoryInMiB")
    """The total amount of GPU memory, in MiB, that the Amazon ECS container agent reported for the GPU. This is the
    memory that's available to containers, and it can be less than the nominal memory of the GPU."""

    remaining_memory_in_mi_b: Optional[int] = Field(default=UNSET, alias="remainingMemoryInMiB")
    """The amount of GPU memory, in MiB, that's available to allocate to new containers that use the nvidiaMps sharing
    strategy. Amazon ECS calculates this value from the memory that it allocated to containers on the GPU, not from the
    memory that the containers use."""

    container_count: Optional[int] = Field(default=UNSET, alias="containerCount")
    """The number of containers that Amazon ECS assigned to the GPU. This value is 0 when the sharing mode is IDLE and 1
    when the sharing mode is DEDICATED. Amazon ECS counts the containers that it assigned to the GPU, not the processes
    that are running on it."""


class GpuDeviceDict(TypedDict):
    gpu_id: NotRequired[str]
    sharing_mode: NotRequired[SharingModeOrStr]
    total_memory_in_mi_b: NotRequired[int]
    remaining_memory_in_mi_b: NotRequired[int]
    container_count: NotRequired[int]
