from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Format(str, Enum):
    """The format for Service Connect access log output. Choose TEXT for human-readable logs or JSON for structured data
    that integrates well with log analysis tools."""

    TEXT = "TEXT"
    JSON = "JSON"

    __str__ = str.__str__


FormatOrStr: TypeAlias = Annotated[Format | str, open_enum_validator(Format)]
