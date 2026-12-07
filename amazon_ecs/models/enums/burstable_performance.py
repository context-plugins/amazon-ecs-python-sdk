from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BurstablePerformance(str, Enum):
    """Indicates whether to include burstable performance instance types (T2, T3, T3a, T4g). Set to included to allow
    burstable instances, excluded to exclude them, or required to use only burstable instances."""

    INCLUDED = "included"
    REQUIRED = "required"
    EXCLUDED = "excluded"

    __str__ = str.__str__


BurstablePerformanceOrStr: TypeAlias = Annotated[BurstablePerformance | str, open_enum_validator(BurstablePerformance)]
