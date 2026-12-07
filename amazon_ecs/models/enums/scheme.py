from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Scheme(str, Enum):
    """Specifies whether the load balancers the gateway manages are internet-facing or internal. The default is
    internet-facing."""

    INTERNET_FACING = "internet-facing"
    INTERNAL = "internal"

    __str__ = str.__str__


SchemeOrStr: TypeAlias = Annotated[Scheme | str, open_enum_validator(Scheme)]
