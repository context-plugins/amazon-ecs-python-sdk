from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InferenceAccelerator(SdkBaseModel):
    device_name: str = Field(alias="deviceName")
    """The Elastic Inference accelerator device name. The deviceName must also be referenced in a container definition
    as a ResourceRequirement."""

    device_type: str = Field(alias="deviceType")
    """The Elastic Inference accelerator type to use."""


class InferenceAcceleratorDict(TypedDict):
    device_name: str
    device_type: str
