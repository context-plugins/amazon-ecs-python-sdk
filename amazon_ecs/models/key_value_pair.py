from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KeyValuePair(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the key-value pair. For environment variables, this is the name of the environment variable."""

    value: Optional[str] = UNSET
    """The value of the key-value pair. For environment variables, this is the value of the environment variable."""


class KeyValuePairDict(TypedDict):
    name: NotRequired[str]
    value: NotRequired[str]
