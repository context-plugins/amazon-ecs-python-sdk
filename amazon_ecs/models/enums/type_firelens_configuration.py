from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeFirelensConfiguration(str, Enum):
    """The log router to use. The valid values are fluentd or fluentbit."""

    FLUENTD = "fluentd"
    FLUENTBIT = "fluentbit"

    __str__ = str.__str__


TypeFirelensConfigurationOrStr: TypeAlias = Annotated[
    TypeFirelensConfiguration | str, open_enum_validator(TypeFirelensConfiguration)
]
