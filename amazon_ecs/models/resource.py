from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Resource(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the resource, such as CPU, MEMORY, PORTS, PORTS_UDP, or a user-defined resource."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of the resource. Valid values: INTEGER, DOUBLE, LONG, or STRINGSET."""

    double_value: Optional[float] = Field(default=UNSET, alias="doubleValue")
    """When the doubleValue type is set, the value of the resource must be a double precision floating-point type."""

    long_value: Optional[int] = Field(default=UNSET, alias="longValue")
    """When the longValue type is set, the value of the resource must be an extended precision floating-point type."""

    integer_value: Optional[int] = Field(default=UNSET, alias="integerValue")
    """When the integerValue type is set, the value of the resource must be an integer."""

    string_set_value: Optional[list[str]] = Field(default=UNSET, alias="stringSetValue")
    """When the stringSetValue type is set, the value of the resource must be a string type."""


class ResourceDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[str]
    double_value: NotRequired[float]
    long_value: NotRequired[int]
    integer_value: NotRequired[int]
    string_set_value: NotRequired[list[str]]
