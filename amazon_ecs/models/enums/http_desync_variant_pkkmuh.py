from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpDesyncVariantPkkmuh(str, Enum):
    """The desync mitigation mode for the load balancers that the gateway manages."""

    MONITOR = "monitor"
    DEFENSIVE = "defensive"
    STRICTEST = "strictest"

    __str__ = str.__str__


HttpDesyncVariantPkkmuhOrStr: TypeAlias = Annotated[
    HttpDesyncVariantPkkmuh | str, open_enum_validator(HttpDesyncVariantPkkmuh)
]
