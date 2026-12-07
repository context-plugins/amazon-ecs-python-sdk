from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InferenceAcceleratorOverride(SdkBaseModel):
    device_name: Optional[str] = Field(default=UNSET, alias="deviceName")
    """The Elastic Inference accelerator device name to override for the task. This parameter must match a deviceName
    specified in the task definition."""

    device_type: Optional[str] = Field(default=UNSET, alias="deviceType")
    """The Elastic Inference accelerator type to use."""


class InferenceAcceleratorOverrideDict(TypedDict):
    device_name: NotRequired[str]
    device_type: NotRequired[str]
