from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BareMetal(str, Enum):
    """Indicates whether to include bare metal instance types. Set to included to allow bare metal instances, excluded
    to exclude them, or required to use only bare metal instances."""

    INCLUDED = "included"
    REQUIRED = "required"
    EXCLUDED = "excluded"

    __str__ = str.__str__


BareMetalOrStr: TypeAlias = Annotated[BareMetal | str, open_enum_validator(BareMetal)]
