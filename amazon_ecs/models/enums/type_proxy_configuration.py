from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeProxyConfiguration(str, Enum):
    """The proxy type. The only supported value is APPMESH."""

    APPMESH = "APPMESH"

    __str__ = str.__str__


TypeProxyConfigurationOrStr: TypeAlias = Annotated[
    TypeProxyConfiguration | str, open_enum_validator(TypeProxyConfiguration)
]
