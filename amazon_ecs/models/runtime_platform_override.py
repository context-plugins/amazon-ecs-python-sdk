from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RuntimePlatformOverride(SdkBaseModel):
    cpu_architecture: Optional[str] = Field(default=UNSET, alias="cpuArchitecture")
    """The CPU architecture that tasks in this service revision run on. This value might differ from the architecture
    declared in the task definition—for example, when Amazon ECS detects an architecture mismatch during an Amazon ECS
    Express deployment and runs tasks on a different architecture. You can't set this value. Valid values: X86_64 - The
    x86 64-bit architecture. ARM64 - The 64-bit ARM architecture."""


class RuntimePlatformOverrideDict(TypedDict):
    cpu_architecture: NotRequired[str]
