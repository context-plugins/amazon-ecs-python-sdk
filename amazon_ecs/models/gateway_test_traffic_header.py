from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GatewayTestTrafficHeader(SdkBaseModel):
    name: str
    """The name of the header to match for test traffic routing."""

    values: list[str]
    """The header values to match for test traffic routing."""


class GatewayTestTrafficHeaderDict(TypedDict):
    name: str
    values: list[str]
