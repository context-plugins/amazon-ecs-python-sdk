from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .runtime_platform_override import RuntimePlatformOverride, RuntimePlatformOverrideDict


class ServiceRevisionOverrides(SdkBaseModel):
    runtime_platform: Optional[RuntimePlatformOverride] = Field(default=UNSET, alias="runtimePlatform")


class ServiceRevisionOverridesDict(TypedDict):
    runtime_platform: NotRequired[RuntimePlatformOverrideDict]
