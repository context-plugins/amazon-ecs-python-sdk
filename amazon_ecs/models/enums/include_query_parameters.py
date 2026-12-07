from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IncludeQueryParameters(str, Enum):
    """Specifies whether to include query parameters in Service Connect access logs. When enabled, query parameters from
    HTTP requests are included in the access logs. Consider security and privacy implications when enabling this
    feature, as query parameters may contain sensitive information such as request IDs and tokens. By default, this
    parameter is DISABLED."""

    DISABLED = "DISABLED"
    ENABLED = "ENABLED"

    __str__ = str.__str__


IncludeQueryParametersOrStr: TypeAlias = Annotated[
    IncludeQueryParameters | str, open_enum_validator(IncludeQueryParameters)
]
